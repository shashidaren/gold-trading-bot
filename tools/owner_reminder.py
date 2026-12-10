#!/usr/bin/env python3
"""owner_reminder.py — ping the owner on Telegram ONLY when a human must act.

The owner asked (2026-12-10): "a reminder in telegram, when u need my involvement
can solve this" — they are struggling to manage the session queue by hand and want
to be told, not to keep checking.

WHAT IT DOES
    Runs the read-only ritual reads (feed forensics, handoff freshness, LIVE gate)
    and decides whether the next step needs the OWNER or the HOST. If yes, it
    reports NEEDS YOU; if everything is agent-fixable or quiet, it reports
    nothing to do and autosync stays silent about it.

    Only `tools/autosync.sh` sends Telegram (same rule as `tools/box_alert.py`:
    "Only autosync sends Telegram notifications"). This tool NEVER sends. It
    prints one line for the autosync digest (`--quiet`); when that line says
    NEEDS YOU, autosync adds it to its incident block and sends immediately
    (buzz, not silent). Standalone use is preview only (`--dry-run`).

WHAT IT IS NOT
    * Not a deploy, not a judgement, not a sign-off. It places no order, imports
      no engine module, never writes trades.csv / status.json /
      forward_test_log.csv, and never changes SL_CLEAR_ATR, CLEAR15_CUTOVER,
      TRADING_MODE or any registered bar. The only file it writes is its own
      dedupe state (default: $GOLD_DATA_DIR/owner_reminder_state.json).
    * Not a signal and not an edge. It reports blockers; it never authorises
      a strategy change, a window judgement, or LIVE trading (G2 stays owner-only).

TRIGGERS (owner involvement needed)
    Urgent (immediate, 24 h cooldown per reason-set):
      - BOTH FEEDS DOWN holes in the trailing 14 d (`feed_forensics.py`) —
        host/terminal investigation needed (§6 rule 1: feed first, no judgement
        on bad data). Exposed trades make it urgent even if the hole is old.
      - HANDOFF STALE — a session refresh is overdue (agent-fixable, but the
        owner should know if it persists; autosync's 📝 line is advisory only).
    Standing (weekly, 7 d cooldown — these are always true until the owner/host acts):
      - A2: new $0.57 pre-registration + host-flat verification (Option B,
        2026-12-06). Cannot deploy under the lapsed registration.
      - B5: DEMO-account evidence + 48 h run (host/operator only).
      - A8: manual pressure/hold rule undefined (owner definition needed).
      - LIVE gate MANUAL items (cost_model, demo_evidence, edge_evidence).

USAGE
    python3 tools/owner_reminder.py --once        # decide once (default); prints summary
    python3 tools/owner_reminder.py --dry-run     # preview the message, write nothing
    python3 tools/owner_reminder.py --quiet       # one digest line (tools/autosync.sh)
    python3 tools/owner_reminder.py --json        # machine-readable decision
    python3 tools/owner_reminder.py --test        # disabled: only autosync sends

ENVIRONMENT (read from process env first, then $GOLD_DATA_DIR/.env)
    GOLD_OWNER_REMINDER=0                 disable without uninstalling (never pings)
    GOLD_OWNER_REMINDER_COOLDOWN_H (24)   min hours between urgent pings for the same reason-set
    GOLD_OWNER_REMINDER_STANDING_DAYS (7) min days between standing-only pings
    GOLD_OWNER_REMINDER_STATE             dedupe state file (owner_reminder_state.json)
    GOLD_DATA_DIR / GOLD_ENV_FILE         same overrides the other tools honour

    Only the GOLD_OWNER_REMINDER* keys above are taken from the env file. This tool
    never reads the Telegram pair — it never sends, so it holds no secret.

LIVENESS / DEDUPE
    The state file records the last reported reason-set hash and time. The same
    reason-set inside the cooldown reports "suppressed (cooldown)" instead of
    NEEDS YOU, so a 3-hourly autosync cannot spam. A NEW reason (e.g. a fresh
    feed hole) has a new hash and pings immediately.

Read-only, stdlib only. It never exits non-zero for a decision it declined to ping.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import sys
from datetime import datetime, timedelta, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
sys.path.insert(0, ROOT)

UTC = timezone.utc

DATA_DIR = os.getenv("GOLD_DATA_DIR", "/opt/gold")
ENV_FILE = os.getenv("GOLD_ENV_FILE", os.path.join(DATA_DIR, ".env"))
STATE_FILE = os.getenv("GOLD_OWNER_REMINDER_STATE",
                       os.path.join(DATA_DIR, "owner_reminder_state.json"))
# The only settings taken from ENV_FILE (when the process environment lacks them).
ENV_KEYS = ("GOLD_OWNER_REMINDER", "GOLD_OWNER_REMINDER_COOLDOWN_H",
            "GOLD_OWNER_REMINDER_STANDING_DAYS", "GOLD_OWNER_REMINDER_STATE")
DEFAULT_COOLDOWN_H = 24.0
DEFAULT_STANDING_DAYS = 7.0
FEED_DAYS = 14  # B5's registered acceptance window (EXECUTION-PLAN §6 rule 1)


def utcnow():
    return datetime.now(UTC).replace(tzinfo=None)


# ─────────────────────────────────────────────────────────── settings (env + .env file)
def read_env_file(path=ENV_FILE):
    """KEY=VALUE pairs from a systemd-EnvironmentFile / dotenv style file. Never raises.

    Blank lines and `#` / `;` comments are skipped, an `export ` prefix is tolerated and
    one pair of matching surrounding quotes is stripped. There is no variable expansion
    and no inline-comment stripping, which matches systemd. A later line wins, as it
    does for systemd and python-dotenv. A missing or unreadable file gives {}.
    """
    out = {}
    try:
        with open(path, encoding="utf-8", errors="replace") as f:
            lines = f.read().splitlines()
    except (OSError, TypeError):
        return out
    for raw in lines:
        line = raw.strip()
        if not line or line[0] in "#;":
            continue
        if line.startswith("export "):
            line = line[len("export "):].lstrip()
        key, sep, value = line.partition("=")
        key, value = key.strip(), value.strip()
        if not sep or not key:
            continue
        if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
            value = value[1:-1]
        out[key] = value
    return out


def apply_env_file(path=ENV_FILE, environ=None, keys=ENV_KEYS):
    """Fill the owner-reminder settings the environment LACKS from the env file.

    The process environment always wins, as with engine.py's load_dotenv(). Only
    `keys` are copied: this tool has no business holding the Telegram pair or the
    feed's API key. Returns the NAMES filled, never the values.
    """
    environ = os.environ if environ is None else environ
    values = read_env_file(path)
    filled = []
    for key in keys:
        if values.get(key) and not environ.get(key):
            environ[key] = values[key]
            filled.append(key)
    return filled


def reminder_enabled(env=None):
    env = os.environ if env is None else env
    return (env.get("GOLD_OWNER_REMINDER") or "1").strip().lower() not in (
        "0", "false", "no", "off")


def reminder_limits(env=None):
    """The cooldowns in force: env overrides over defaults. Malformed → default."""
    env = os.environ if env is None else env

    def num(key, default, cast):
        try:
            value = cast(env.get(key) or default)
        except (TypeError, ValueError):
            return default
        return value if value > 0 else default

    return {"cooldown_hours": num("GOLD_OWNER_REMINDER_COOLDOWN_H",
                                 DEFAULT_COOLDOWN_H, float),
            "standing_days": num("GOLD_OWNER_REMINDER_STANDING_DAYS",
                                 DEFAULT_STANDING_DAYS, float)}


# ───────────────────────────────────────────────────────────── dedupe state (only write)
def load_state(path=STATE_FILE):
    """{"last_hash": str, "last_sent": iso, "last_standing_sent": iso, "history": [...]}"""
    try:
        with open(path) as f:
            state = json.load(f)
        if isinstance(state, dict):
            state.setdefault("last_hash", None)
            state.setdefault("last_sent", None)
            state.setdefault("last_standing_sent", None)
            state.setdefault("history", [])
            return state
    except (OSError, ValueError):
        pass
    return {"last_hash": None, "last_sent": None,
            "last_standing_sent": None, "history": []}


def save_state(state, path=STATE_FILE):
    """Atomic-ish write of OUR OWN file. Nothing else in the repo is touched."""
    tmp = f"{path}.tmp"
    try:
        with open(tmp, "w") as f:
            json.dump(state, f, indent=1, default=str)
        os.replace(tmp, path)
        return True
    except OSError as exc:
        print(f"owner_reminder: could not write {path}: {exc}", file=sys.stderr)
        return False


def _parse_ts(s):
    if not s:
        return None
    try:
        return datetime.strptime(str(s), "%Y-%m-%d %H:%M:%S")
    except (TypeError, ValueError):
        return None


# ────────────────────────────────────────────────────────────────────────── the reads
def read_feed(root=ROOT, days=FEED_DAYS, now=None):
    """feed_forensics.analyse() on the trailing window. Never raises."""
    try:
        import feed_forensics as FF
        return FF.analyse(root=root, days=days, now=now)
    except Exception as exc:
        return {"error": f"feed_forensics failed to run ({exc})",
                "holes": [], "summary": {"total": 0, "both": [],
                                         "exposed": [], "lost_open_minutes": 0}}


def read_handoff(root=ROOT):
    """handoff_check verdict. Never raises. Returns (verdict, detail).

    Mirrors handoff_check.main()'s STALE definition: compare() rows with
    verdict STALE plus doc_consistency()/doc_structure() problems.
    """
    try:
        import handoff_check as HC
        path = os.path.join(root, "docs", "HANDOFF.md")
        _lines, _start, _end, doc = HC.read_block(path)
        with open(path, encoding="utf-8") as fh:
            text = fh.read()
        cost = HC._num(doc.get("cost_usd_per_side")) or HC.DEFAULT_COST_PER_SIDE
        facts = HC.live_facts(root, cost=cost)
        rows = HC.compare(doc, facts)
        problems = HC.doc_consistency(root, doc, text) + HC.doc_structure(text)
        stale = [r for r in rows if r[3] == "STALE"] + [
            ("doc", "", "", "STALE", p) for p in problems]
        if not stale:
            return "FRESH", "snapshot matches the live data"
        first = stale[0]
        return "STALE", f"{len(stale)} problem(s): {first[0]} {first[4]}".rstrip()
    except Exception as exc:
        return "UNKNOWN", f"handoff_check failed to run ({exc})"


def read_live(root=ROOT):
    """live_readiness snapshot: (counts, pending_ids). Never raises."""
    try:
        import live_readiness as LR
        checks, _progress = LR.snapshot(root)
        counts = {s: sum(1 for c in checks if c.get("status") == s)
                  for s in ("PASS", "TODO", "MANUAL")}
        pending = [c.get("id") for c in checks if c.get("status") != "PASS"]
        return counts, pending
    except Exception as exc:
        return {"PASS": 0, "TODO": 0, "MANUAL": 0}, [f"live_readiness failed ({exc})"]


# ────────────────────────────────────────────────────────────────────────── the decision
# Standing blockers: always true until the owner/host acts (EXECUTION-PLAN §3, CHECKLIST §1-§5).
# They are reported weekly, never on every autosync run.
STANDING = [
    ("A2", "new $0.57 pre-registration + host-flat verification (Option B, 2026-12-06)",
     "docs/REVIEW-2026-12-06-a2-window-decision.md"),
    ("B5", "DEMO-account evidence + 48 h run (host/operator only)",
     "docs/CHECKLIST-2026-12-02-host-actions.md"),
    ("A8", "manual pressure/hold rule undefined (owner definition needed)",
     "docs/EXECUTION-PLAN.md"),
]


def decide(feed=None, handoff=None, live=None, now=None, state=None,
           limits=None, enabled=True):
    """Pure: given the three reads, is the owner needed, and is a ping due?

    `feed` is feed_forensics.analyse()'s dict, `handoff` is (verdict, detail),
    `live` is (counts, pending_ids). `state` is load_state()'s dict.
    Returns a decision dict with `needs_owner`, `due`, `urgent`, `standing`,
    `reasons`, `hash`, `message` and `line`.
    """
    now = now or utcnow()
    state = state or load_state()
    limits = limits or reminder_limits()
    feed = feed if feed is not None else read_feed()
    handoff = handoff if handoff is not None else read_handoff()
    live = live if live is not None else read_live()

    urgent = []
    # Feed: BOTH FEEDS DOWN in the trailing window (§6 rule 1 — feed first).
    holes = (feed or {}).get("holes") or []
    summary = (feed or {}).get("summary") or {}
    both = summary.get("both") or [h for h in holes if h.get("kind") == "BOTH FEEDS DOWN"]
    exposed = summary.get("exposed") or [h for h in holes if h.get("trades")]
    if both:
        lost = summary.get("lost_open_minutes") or sum(h.get("open_min", 0) for h in both)
        exp_txt = ""
        if exposed:
            nums = ", ".join(f"#{t['num']} {t['side']}"
                             for h in exposed for t in h.get("trades", []))
            exp_txt = f", exposed: {nums} (not judgeable)"
        urgent.append({
            "key": "feed",
            "text": (f"Feed: {len(both)} BOTH FEEDS DOWN hole(s) in {FEED_DAYS} d "
                     f"({lost:.0f} open min{exp_txt}) — host investigation needed"),
            "doc": "docs/REVIEW-2026-12-06-collection-676-refresh.md",
        })
    elif (feed or {}).get("error"):
        urgent.append({"key": "feed-error",
                       "text": f"Feed check failed: {feed['error']}",
                       "doc": "docs/ANALYSIS-2026-11-22-feed-holes-november.md"})
    # Handoff: STALE means a session refresh is overdue.
    verdict, detail = handoff
    if verdict == "STALE":
        urgent.append({"key": "handoff",
                       "text": f"Handoff STALE ({detail}) — session refresh needed",
                       "doc": "docs/HANDOFF.md"})
    # Standing: always true until owner/host acts. Weekly only.
    counts, pending = live
    standing = [{"key": k, "text": f"{k}: {t}", "doc": d} for k, t, d in STANDING]
    manual = [p for p in pending if p in ("cost_model", "demo_evidence", "edge_evidence")]
    if manual:
        standing.append({"key": "live-manual",
                         "text": f"LIVE gate MANUAL: {', '.join(manual)} (gate CLOSED)",
                         "doc": "tools/live_readiness.py"})

    needs_owner = bool(urgent or standing)
    # Hash the URGENT reason-set (standing is constant, so it would never change).
    reason_keys = sorted(r["key"] for r in urgent)
    digest = hashlib.sha256("|".join(reason_keys).encode()).hexdigest()[:12] if urgent else "standing"

    # Due? Urgent: new hash or cooldown passed. Standing-only: standing cooldown passed.
    due = False
    suppress_reason = None
    if not enabled:
        suppress_reason = "disabled (GOLD_OWNER_REMINDER=0)"
    elif urgent:
        last = _parse_ts(state.get("last_sent"))
        if state.get("last_hash") != digest:
            due = True
        elif last is None or (now - last).total_seconds() >= limits["cooldown_hours"] * 3600:
            due = True
        else:
            suppress_reason = f"suppressed (same urgent reason-set < {limits['cooldown_hours']:g} h)"
    elif standing:
        last = _parse_ts(state.get("last_standing_sent"))
        if last is None or (now - last).total_seconds() >= limits["standing_days"] * 86400:
            due = True
        else:
            suppress_reason = f"suppressed (standing < {limits['standing_days']:g} d)"
    else:
        suppress_reason = "nothing needs the owner"

    reasons = urgent + standing
    message = format_message(urgent, standing, counts, now) if (urgent or standing) else ""
    line = format_line(due, urgent, standing, suppress_reason, counts)
    return {"needs_owner": needs_owner, "due": due, "urgent": urgent,
            "standing": standing, "reasons": reasons, "hash": digest,
            "suppress_reason": suppress_reason, "counts": counts,
            "message": message, "line": line, "now": now}


def record_report(state, decision, path=STATE_FILE):
    """Book a DUE report in our own state (so the next run dedupes). Returns state."""
    now = decision["now"]
    state["last_hash"] = decision["hash"]
    if decision["urgent"]:
        state["last_sent"] = now.strftime("%Y-%m-%d %H:%M:%S")
    else:
        state["last_standing_sent"] = now.strftime("%Y-%m-%d %H:%M:%S")
    state.setdefault("history", []).append(
        {"ts": now.strftime("%Y-%m-%d %H:%M:%S"), "hash": decision["hash"],
         "urgent": [r["key"] for r in decision["urgent"]]})
    state["history"] = state["history"][-30:]
    save_state(state, path)
    return state


def format_message(urgent, standing, counts, now):
    """Full Telegram text (previewed by --dry-run; autosync sends the --quiet line)."""
    lines = [f"🔔 gold owner reminder — {now.strftime('%m-%d %H:%M')} UTC",
             f"Needs you: {len(urgent) + len(standing)} item(s). Paper only — LIVE gate "
             f"CLOSED ({counts.get('PASS', 0)} PASS / {counts.get('TODO', 0)} TODO / "
             f"{counts.get('MANUAL', 0)} MANUAL). No order, no deploy."]
    for i, r in enumerate(urgent + standing, 1):
        lines.append(f"{i}. {r['text']} — {r['doc']}")
    lines.append("Reply in chat when done. Silent = nothing needs you.")
    return "\n".join(lines)


def format_line(due, urgent, standing, suppress_reason, counts):
    """One digest line for tools/autosync.sh. No secrets, no traceback."""
    gate = (f"{counts.get('PASS', 0)} PASS / {counts.get('TODO', 0)} TODO / "
            f"{counts.get('MANUAL', 0)} MANUAL")
    if due:
        keys = ", ".join(r["key"] for r in urgent) or "standing"
        return f"owner reminder: NEEDS YOU ({keys}) · LIVE {gate} · paper only"
    if urgent or standing:
        return f"owner reminder: {suppress_reason} · LIVE {gate} · paper only"
    return f"owner reminder: nothing needs the owner · LIVE {gate} · paper only"


def digest_line(state, decision=None, now=None, env=None):
    """One line for the autosync digest (pure wrapper for tests)."""
    env = os.environ if env is None else env
    if not reminder_enabled(env):
        return "owner reminder: disabled (GOLD_OWNER_REMINDER=0)"
    decision = decision or decide(now=now, state=state)
    return decision["line"]


# ───────────────────────────────────────────────────────────────────────────── CLI
def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--once", action="store_true", help="decide once and exit (default)")
    ap.add_argument("--dry-run", action="store_true",
                    help="never write state; print the message it would report")
    ap.add_argument("--test", action="store_true",
                    help="disabled: only autosync sends Telegram notifications")
    ap.add_argument("--quiet", action="store_true",
                    help="print only the one-line digest used by tools/autosync.sh")
    ap.add_argument("--json", action="store_true", help="print the decision as JSON")
    ap.add_argument("--root", default=ROOT, help="repository root (default: this checkout)")
    ap.add_argument("--days", type=int, default=FEED_DAYS,
                    help=f"feed window in days (default {FEED_DAYS})")
    ap.add_argument("--state", default=None,
                    help=f"dedupe state file (default $GOLD_OWNER_REMINDER_STATE, "
                         f"else {os.path.join(DATA_DIR, 'owner_reminder_state.json')})")
    ap.add_argument("--env-file", default=ENV_FILE,
                    help=f"settings file read for keys the environment lacks (default {ENV_FILE}; "
                         f"/dev/null = environment only)")
    args = ap.parse_args(argv)

    apply_env_file(args.env_file)
    if not args.state:
        args.state = (os.getenv("GOLD_OWNER_REMINDER_STATE")
                      or os.path.join(DATA_DIR, "owner_reminder_state.json"))

    if args.test:
        print("owner reminder: disabled (only autosync sends Telegram notifications)")
        return 0

    now = utcnow()
    state = load_state(args.state)
    decision = decide(feed=read_feed(args.root, args.days, now),
                      handoff=read_handoff(args.root),
                      live=read_live(args.root),
                      now=now, state=state,
                      limits=reminder_limits(), enabled=reminder_enabled())

    if args.quiet:
        print(decision["line"])
        if decision["due"] and not args.dry_run:
            record_report(state, decision, args.state)
        return 0

    if args.json:
        print(json.dumps({k: decision[k] for k in
                          ("needs_owner", "due", "urgent", "standing", "hash",
                           "suppress_reason", "counts", "message", "line")},
                         indent=2, default=str))
        if decision["due"] and not args.dry_run:
            record_report(state, decision, args.state)
        return 0

    if args.dry_run:
        print(decision["message"] or decision["line"])
        print(f"[{decision['line']}]")
        return 0

    # --once (default): print summary, book a due report so the next run dedupes.
    print(decision["message"] or decision["line"])
    print(f"[{decision['line']}]")
    if decision["due"]:
        record_report(state, decision, args.state)
    return 0


if __name__ == "__main__":
    sys.exit(main())
