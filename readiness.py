#!/usr/bin/env python3
"""readiness — display-only read layer for the dashboard's 🚦 Readiness tab.

Like pressure.py / chart.py this module is stdlib-only, read-only, never imports
engine.py and never writes a file. It answers three owner questions in one view:

  * **How many days?** elapsed forward-test/era days and the days left to each
    conditional gate (cost sample, DST cross-check, registered window, edge
    review, live-readiness review). These are ESTIMATES, never deadlines.
  * **What is completed?** a dated milestone list (mirror of
    docs/EXECUTION-PLAN.md §4 — update both together).
  * **What is pending?** the live `tools/live_readiness.py` checks (TODO/MANUAL)
    plus the owner/host blockers that no code change can clear.

The single source of truth for the LIVE gate is `tools/live_readiness.py`; this
module only formats it. `readiness_view(root, now, checks, progress)` accepts an
injected clock and injected data so the tests are hermetic.

CLI (read-only): `python3 readiness.py` / `python3 readiness.py --json`.
"""
import argparse
import json
import math
import os
import sys
from datetime import datetime, timedelta, timezone

ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ROOT, "tools"))

UTC = timezone.utc

# --- dated reference points (UTC) -------------------------------------------
LOG_START = datetime(2026, 9, 1, 14, 25, 2, tzinfo=UTC)      # first bar in the log
CUTOVER = datetime(2026, 10, 6, 3, 0, tzinfo=UTC)             # structural-stop deploy
AUDIT = datetime(2026, 10, 26, 14, 15, tzinfo=UTC)            # full-system audit
US_DST_END = datetime(2026, 11, 1, 6, 0, tzinfo=UTC)          # US-rule cross-check
REGISTERED_END = datetime(2026, 12, 1, 21, 0, tzinfo=UTC)     # structstop1.5 window end
ASSUMED_COST = 0.40                                           # REGISTERED for the CURRENT window
NEXT_COST = 0.57                                              # adopted 2026-11-22 for the NEXT window
COST_AMENDMENT = datetime(2026, 11, 22, 12, 45, tzinfo=UTC)   # when the owner's decision was recorded
NEXT_COST_FROM = datetime(2026, 12, 1, 21, 0, tzinfo=UTC)     # the registered window's date gate
COST_OVERRIDE_RT = 0.70                                       # PREREG-2026-10-26 §C cost override

# Conditional research horizons, measured from the audit date. Not promises.
EDGE_RANGE_DAYS = (61, 122)        # ~2–4 months
LIVE_RANGE_DAYS = (183, 365)       # ~6–12 months

# Mirror of docs/EXECUTION-PLAN.md §4 (compact history). Chronological here.
# Every `doc` must exist — tools/test_readiness_tab.py pins that.
MILESTONES = [
    ("2026-09-01", "Forward test started",
     "1-min bar log begins; the whole project stays paper-only.", "archive/PROJECT_LOG.md"),
    ("2026-09-15", "BE ratchet raised to 0.75R",
     "0.30R scratched 77% of trades; 0.75R restored a readable decisive rate.",
     "docs/REVIEW-2026-09-15.md"),
    ("2026-09-21", "240-min max-hold TIME stop live",
     "Caps weekend/long-hold exposure; TIME exits are a neutral bucket.",
     "docs/REVIEW-2026-09-21.md"),
    ("2026-10-06", "Structural stop deployed (0.5 ATR clearance)",
     "Stop must clear the 20-bar level the entry was built on; TP = 1.5 × actual risk.",
     "docs/ANALYSIS-2026-10-05-stop-loss-geometry.md"),
    ("2026-10-19", "Registered time-gate judgement",
     "SCREEN MET, PASS unavailable (n=139); §7 closure-gap REVERT trigger fired.",
     "docs/REVIEW-2026-10-19-struct-stop-judgement.md"),
    ("2026-10-25", "Gap guard + duplicate-number fix deployed",
     "30-min entries-only daily-closure guard; `71317da` into the closed weekend market.",
     "docs/PREREG-2026-10-25-gap-guard-daily-closure.md"),
    ("2026-10-25", "DST-responsive closure derivation",
     "5-break baseline + Day-1/Day-2 ±60 min adaptation; 7 extra smoke checks.",
     "docs/PREREG-2026-10-25-gap-guard-daily-closure.md"),
    ("2026-10-25", "Stop-hunt mark-outs + clearance grid",
     "Deeper stops monotone-better in costed replay; 1.5 ATR passes 3/4 of a pre-declared bar.",
     "docs/ANALYSIS-2026-10-25-stop-hunt-markouts-and-clearance-grid.md"),
    ("2026-10-26", "DST gate MET (+2h, EU rule)",
     "Observed offset change fits 100% of 24 379 rows; `hold_for_dst` released.",
     "docs/REVIEW-2026-10-26-full-system-audit.md"),
    ("2026-10-26", "LIVE-path hardening + 20-check gate",
     "Arm/kill switch, IOC filling from spec, closed-bar dedup; gate CLOSED.",
     "docs/REVIEW-2026-10-26-full-system-audit.md"),
    ("2026-10-26", "Full audit + 'Follow execution plan' queue",
     "Tracks A/B/C, two hard approval gates, and a written definition of live-ready.",
     "docs/EXECUTION-PLAN.md"),
    ("2026-10-27", "Post-DST daily break verified; G1 pack written",
     "Derived guard schedule (20:58, 22:00) matches the first post-DST break; the owner's "
     "approve/reject/hold pack for `structstop1.5` is dated and costed.",
     "docs/BRIEF-2026-10-27-g1-owner-decision.md"),
    ("2026-10-27", "G1 SIGNED — structstop1.5 registered (not deployed)",
     "Owner chose branch (A): one more clearance step instead of the literal §7 revert. The "
     "pre-registration is now the binding bar, A1's tool work is in, and `CLEAR15_CUTOVER` "
     "stays None until the deploy — so the window has not started and nothing is judged.",
     "docs/REVIEW-2026-10-27-g1-decision.md"),
    ("2026-10-28", "B2 — broker-side BE ratchet + 240-min time stop",
     "LIVE mirrors the paper exits at the broker (SLTP to entry at +0.75R, market close at 240 min), so "
     "paper and LIVE are one strategy; gate still CLOSED at 11 PASS / 6 TODO / 3 MANUAL.",
     "docs/REVIEW-2026-10-28-b2-broker-be-time-stop.md"),
    ("2026-11-06", "B3 — position/deal reconciliation",
     "One magic-filtered position adopted at startup, ticket↔trade persisted, realized P&L from broker "
     "deals, ambiguous state fail-closed; 14 PASS / 3 TODO, gate CLOSED.",
     "docs/REVIEW-2026-11-06-b3-position-deal-reconciliation.md"),
    ("2026-11-12", "B4 — LIVE pre-order safety (no code TODO left)",
     "Connection, broker volume/stops limits, leverage-aware margin and a measured cost-as-%-of-R veto "
     "before any order; 17 PASS / 0 TODO / 3 MANUAL, gate CLOSED.",
     "docs/ANALYSIS-2026-11-12-b4-live-order-safety.md"),
    ("2026-11-22", "A6 — all-in cost model + November feed forensics",
     "All four cost legs modelled: spread measured $0.55, swap computed, slippage/commission declared "
     "unobservable with sensitivities (all-in ~$0.57). Three BOTH-FEEDS-DOWN November outages "
     "documented; #819 marked not judgeable. $0.40 stays registered.",
     "docs/ANALYSIS-2026-11-22-a6-all-in-cost-model.md"),
    ("2026-11-22", "A6 cost decision — $0.40 stays, $0.57 for the NEXT window",
     "The registered structstop1.5 bar keeps $0.40 round trip ($0.20/side) because its own cost-override "
     "clause did not fire (measured $0.57 round trip ≤ the pre-declared $0.70), so changing it mid-window "
     "would be exactly the post-outcome re-cost §0 forbids. $0.57 round trip ($0.285/side) is adopted for "
     "the next window and is visible in every cost view rather than swapped in.",
     "docs/REVIEW-2026-11-22-a6-cost-decision.md"),
    ("2026-11-26", "Two manual-trading aids + B5 feed precondition verified on checked-in data",
     "Main's PR #72 landed the display-only 🤝 Manual Trade tab (structural stop on YOUR entry, cost share of 1R, "
     "broker-grid lot table, daily-break clock, private §7 journal); this branch adds the complementary 🧾 Manual "
     "desk (conditions checklist, cost/break-even, private §7 CSV template) and draws the bot's open paper trade on "
     "the chart. Ritual refresh + feed_forensics --days 14 clean, so the trailing 14-day acceptance test for B5 is "
     "met on this snapshot; B5 is still a HOST action. No strategy variable, cost, ledger row or order path changed.",
     "docs/ANALYSIS-2026-11-26-manual-desk.md"),
    ("2026-12-13", "A8 — manual pressure/hold definition confirmed",
     "Owner confirmed the recommended observation-only definition; no strategy or LIVE gate change. Collect ≥100 matched post-stop observations before any screen.",
     "docs/ANALYSIS-2026-12-13-a8-manual-pressure-hold-rule.md"),
]

# Current blockers that no local code commit can clear. Keep this list aligned with current evidence.
BLOCKERS = [
    ("Owner", "A2 — new $0.57 pre-registration",
     "The owner selected Option B: never deploy under the lapsed 2026-10-26 registration. A new dated prospective registration with gates/criteria and a single-variable freeze is required before any deployment; the host must be verified flat at deploy time.",
     "docs/REVIEW-2026-12-06-a2-window-decision.md"),
    ("Host", "Feed gaps + restart durability",
     "Current trailing 14-day feed scan reports three BOTH FEEDS DOWN intervals (922 expected-open minutes), including one SELL #1198 spanning two intervals. Causes are unverified; inspect host/terminal/service logs and verify restart durability before B5.",
     "docs/REVIEW-2026-12-20-state-refresh.md"),
    ("Host", "DEMO account + 48 h evidence (B5)",
     "After feed acceptance is clean, run on a separate DEMO account/data directory and document fill, SL/TP, BE/time management, rejection, disconnect, restart, reconciliation, kill switch and 48 h stability. This cannot be completed from the repository checkout.",
     "docs/DEMO-EVIDENCE-TEMPLATE.md"),
    ("Host", "A9/E1 — 365+ day MT5 M1 history dump",
     "Top offline research prerequisite for larger-N M15/H1 validation in goldbot; requires host-exported history before replay. This is research preparation, not edge evidence or a strategy-change approval.",
     "docs/EXECUTION-PLAN.md"),
    ("Evidence", "Positive net expectancy",
     "The paper book remains net negative at the registered cost. Requires a completed prospective forward window on one unchanged strategy with positive net expectancy after realistic costs.",
     "docs/EXECUTION-PLAN.md"),
    ("Owner", "G2 — real-money approval",
     "Never delegated to 'Follow execution plan'; only consider after durable positive expectancy and the separate live-readiness review.",
     "docs/EXECUTION-PLAN.md"),
]


def _ceil_days(target, now):
    """Whole days until `target` (0 once it has passed); never negative."""
    return max(0, math.ceil((target - now).total_seconds() / 86400.0))


def _elapsed_days(start, now):
    if now < start:
        return 0
    return int((now - start).total_seconds() // 86400)


def _next_weekend_end(now):
    """End of the next complete Sat+Sun weekend (Sunday 23:59 UTC)."""
    days_until_sunday = (6 - now.weekday()) % 7
    sunday = (now + timedelta(days=days_until_sunday)).replace(hour=23, minute=59,
                                                                second=0, microsecond=0)
    if sunday <= now:
        sunday += timedelta(days=7)
    return sunday


def _date(dt):
    return dt.strftime("%Y-%m-%d") if dt else "—"


def _row(rid, label, state, days_text, target, detail):
    tones = {"done": "ok", "active": "warn", "pending": "muted",
             "blocked": "block", "conditional": "muted"}
    return dict(id=rid, label=label, state=state, tone=tones.get(state, "muted"),
                days_text=days_text, target=target, detail=detail)


def build_timeline(now, progress, counts):
    """Ordered timeline rows — the 'gauge in days' the owner asked for."""
    pg = progress or {}
    days_done = pg.get("complete_days", 0)
    days_target = pg.get("target_days", 14)
    weekends_done = pg.get("weekends", 0)
    weekends_target = pg.get("target_weekends", 2)
    med = pg.get("median_spread")

    days_short = max(0, days_target - days_done)
    weekend_end = _next_weekend_end(now)
    weekend_days = _ceil_days(weekend_end, now)
    cost_days_left = max(days_short, weekend_days) if weekends_done < weekends_target else days_short
    cost_met = days_short == 0 and weekends_done >= weekends_target
    cost_eta = "met" if cost_met else _date(now + timedelta(days=cost_days_left))

    edge_lo, edge_hi = EDGE_RANGE_DAYS
    live_lo, live_hi = LIVE_RANGE_DAYS

    return [
        _row("forward_test", "Forward test running", "done",
             f"{_elapsed_days(LOG_START, now)} d elapsed", _date(LOG_START),
             "Paper-only since the first 1-min bar. No real order has ever been placed."),
        _row("structstop_era", "Structural-stop era", "active",
             f"{_elapsed_days(CUTOVER, now)} d elapsed", _date(CUTOVER),
             "One unchanged geometry. SCREEN MET at its registered gate; PASS arm lapsed."),
        _row("cost_basis", "Cost basis — which number is binding", "done", "set",
             _date(COST_AMENDMENT),
             f"The old, never-started structstop1.5 registration at ${ASSUMED_COST:.2f} RT is lapsed; "
             f"do not deploy under it. The owner requires a new prospective registration at "
             f"${NEXT_COST:.2f} RT before its first trade. No new window is active."),
        _row("cost_sample", f"Cost sample {days_target} days / {weekends_target} weekends",
             "done" if cost_met else "active",
             "met" if cost_met else f"~{cost_days_left} d left", cost_eta,
             f"{days_done}/{days_target} complete UTC days, {weekends_done}/{weekends_target} weekends"
             + (f"; median spread ${med:.2f}" if med is not None else "")
             + (". Sample met — it no longer gates anything; the binding cost is the row above." if cost_met
                else f". Keep the registered ${ASSUMED_COST:.2f} round trip until met.")),
        _row("dst_us", "US DST discriminating window", "active",
             f"~{_ceil_days(US_DST_END, now)} d left", _date(US_DST_END),
             "Cross-check only: the EU rule is already confirmed on observed offsets (+2h)."),
        _row("g1", "G1 — pre-registration sign-off", "done", "signed", "2026-10-27",
             "Owner chose branch (A): `structstop1.5` is registered as the binding bar for one "
             "window. The sign-off preceded any post-change trade (BUY #723 was still open under "
             "0.5 ATR), which is what §1 of the PREREG required."),
        _row("a2", "A2 — new prospective registration + deploy", "pending", "owner / host", "after new registration",
             "Owner Option B (2026-12-06): do NOT deploy under the lapsed registration. First prepare and approve a new dated $0.57 RT pre-registration with prospective gates and a single-variable freeze; only then consider deployment after contemporaneous host-flat verification. Local flatness is not host evidence."),
        _row("window_15", "structstop1.5 window (new registration required)", "pending",
             "not started", "lapsed 2026-12-01",
             "The old window never started and its date gate lapsed before deployment; no PASS/FAIL was judged. A new prospective registration is required; no time estimate is a deadline."),
        _row("b2", "B2 — broker-side BE ratchet + 240-min time stop", "done", "done", "2026-10-28",
             "The broker now holds both engine-side exit rules (SLTP to entry at +0.75R, market close at "
             "240 min, booked through the same TIME path). Call-graph checks, 18 fake-MT5 tests, smoke "
             "Scenario AC. Gate still CLOSED — this is code/evidence, not demo evidence."),
        _row("b3", "B3 — position/deal reconciliation", "done", "done", "2026-11-06",
             "Startup adopts one valid magic-filtered position, ticket↔trade number persists, realized P&L "
             "comes from broker deals (profit + commission + swap + fee), and ambiguous state blocks new "
             "exposure. 25 fake-MT5 tests, smoke Scenario AC. Code evidence, not DEMO evidence."),
        _row("b4", "B4 — LIVE pre-order safety", "done", "done", "2026-11-12",
             "Connection (`connected` + `trade_allowed`), broker volume/stops limits, leverage-aware margin "
             "and a measured cost-as-%-of-R veto. 28 hermetic tests + smoke Scenario AD. **No code TODO "
             "remains**; the gate is CLOSED on the three MANUAL items alone."),
        _row("a6", "A6 — all-in cost model", "done", "done", "2026-11-22",
             "Spread measured ($0.55), swap computed (−$2.66 both-sided), slippage and commission "
             "DECLARED unobservable with sensitivities → all-in ~$0.57. Owner decision is recorded: "
             "$0.40 remains historical for the lapsed registration; $0.57 must be specified in any new window."),
        _row("track_b", "LIVE execution engineering (Track B)", "active",
             f"{counts['todo']} TODO · {counts['manual']} MANUAL", "B5 next (host)",
             "Every code check is PASS; each remaining step is host/operator evidence."),
        _row("demo", "DEMO-account evidence (B5)", "blocked", "— (host)", "host action",
             "Host-only: separate DEMO account and data dir, plus fill/SLTP/BE/time/rejection/disconnect/restart/reconciliation/kill-switch evidence and 48 h stable operation. The captured account spec says REAL. Current trailing 14-day feed acceptance is NOT clean (three BOTH FEEDS DOWN holes, 922 expected-open minutes); investigate and verify restart durability before starting the DEMO run. See docs/REVIEW-2026-12-20-state-refresh.md."),
        _row("edge_review", "Independent edge reassessment (2–4 months)", "conditional",
             f"~{edge_lo}–{edge_hi} d",
             f"{_date(AUDIT + timedelta(days=edge_lo))} – {_date(AUDIT + timedelta(days=edge_hi))}",
             "Only after PASS: positive net expectancy after measured costs on an independent sample."),
        _row("live_review", "G2 — separate live-readiness review (6–12 months)", "conditional",
             f"~{live_lo}–{live_hi} d",
             f"{_date(AUDIT + timedelta(days=live_lo))} – {_date(AUDIT + timedelta(days=live_hi))}",
             "Both tracks complete + explicit owner approval. No date can be promised."),
    ]


def readiness_view(root=ROOT, now=None, checks=None, progress=None):
    """Build the whole read-only view. `now`/`checks`/`progress` are injectable."""
    now = now or datetime.now(UTC)
    if now.tzinfo is None:
        now = now.replace(tzinfo=UTC)
    reason = None
    if checks is None or progress is None:
        try:
            import live_readiness as LR
            from_checks, from_progress = LR.snapshot(root)
            checks = checks if checks is not None else from_checks
            progress = progress if progress is not None else from_progress
        except Exception as exc:
            reason = f"readiness checks unavailable: {exc}"
            checks = checks or []
            progress = progress or {}

    if reason is None and not checks:
        # Never render a confident "0 checks" timeline: an unreadable scorecard
        # is a failure, not a closed gate with zero evidence.
        reason = "no checks returned by tools/live_readiness.py"
    counts = {
        "pass": sum(1 for c in checks if c.get("status") == "PASS"),
        "todo": sum(1 for c in checks if c.get("status") == "TODO"),
        "manual": sum(1 for c in checks if c.get("status") == "MANUAL"),
        "total": len(checks),
    }
    gate_open = bool(checks) and all(
        c.get("status") == "PASS" for c in checks if c.get("blocking", True))

    pg = progress or {}
    med = pg.get("median_spread")
    newest = pg.get("newest_ts")
    return {
        "ok": reason is None and bool(checks),
        "reason": reason,
        "as_of": now.strftime("%Y-%m-%d %H:%M UTC"),
        "gate": {
            "open": gate_open,
            "label": "OPEN" if gate_open else "CLOSED",
            "counts": counts,
            "headline": ("All blocking checks pass — still needs G2 owner approval"
                         if gate_open else "No real orders — paper forward test only"),
        },
        "elapsed": {
            "forward_test_days": _elapsed_days(LOG_START, now),
            "era_days": _elapsed_days(CUTOVER, now),
            "since_audit_days": _elapsed_days(AUDIT, now),
            "as_of_data": (datetime.fromtimestamp(newest, UTC).strftime("%Y-%m-%d %H:%M UTC")
                           if newest else "—"),
        },
        "progress": {
            "days_done": pg.get("complete_days", 0),
            "days_target": pg.get("target_days", 14),
            "weekends_done": pg.get("weekends", 0),
            "weekends_target": pg.get("target_weekends", 2),
            "median_spread_text": f"${med:.2f}" if med is not None else "—",
            "assumed_cost_text": f"${ASSUMED_COST:.2f}",
            "next_cost_text": f"${NEXT_COST:.2f}",
            "next_cost_from": _date(NEXT_COST_FROM),
            "rows": pg.get("rows", 0),
            "offsets": pg.get("offsets", []),
            "filling_flags": pg.get("filling_flags") or [],
        },
        "timeline": build_timeline(now, pg, counts),
        "completed": [dict(date=d, title=t, detail=x, doc=doc)
                      for d, t, x, doc in reversed(MILESTONES)],
        "blockers": [dict(who=w, what=t, why=x, doc=doc) for w, t, x, doc in BLOCKERS],
        "pending_checks": [dict(c) for c in checks if c.get("status") != "PASS"],
        "checks": [dict(c) for c in checks],
        "disclaimer": (
            "Day counts are conditional estimates from the checked-in data, not deadlines or a "
            "profit forecast. A PASS is a code/evidence check, NOT a demo-test result. Time "
            "elapsed, a higher win rate or a bigger mixed-era trade count cannot substitute for "
            "positive expectancy after realistic costs. G2 (real money) is never implied here."),
        "sources": ["docs/EXECUTION-PLAN.md", "docs/REVIEW-2026-10-26-full-system-audit.md",
                    "tools/live_readiness.py", "docs/REVIEW-2026-10-20-live-readiness-timeline.md"],
    }


def _text(view):
    lines = [f"Readiness @ {view['as_of']} — LIVE GATE {view['gate']['label']}",
             f"checks: {view['gate']['counts']}",
             "", "TIMELINE (days)"]
    for row in view["timeline"]:
        lines.append(f"  {row['days_text']:<22} {row['label']}  [{row['state']}] {row['target']}")
    lines += ["", "COMPLETED"]
    for m in view["completed"]:
        lines.append(f"  {m['date']}  {m['title']}")
    lines += ["", "PENDING / BLOCKED"]
    for b in view["blockers"]:
        lines.append(f"  {b['who']}: {b['what']}")
    for c in view["pending_checks"]:
        lines.append(f"  {c['status']:<6} {c['id']}")
    lines += ["", view["disclaimer"]]
    return "\n".join(lines)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--root", default=ROOT)
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args(argv)
    view = readiness_view(a.root)
    print(json.dumps(view, indent=2) if a.json else _text(view))
    return 0


if __name__ == "__main__":
    sys.exit(main())
