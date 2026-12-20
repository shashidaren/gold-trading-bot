# Owner reminder — Telegram only when a human must act

**Owner ask (2026-12-10):** *"a reminder in telegram, when u need my involvement can solve this."*
The owner is struggling to manage the execution-plan queue by hand and wants to be told,
not to keep checking. This tool is the answer: **silent when nothing needs you, one
Telegram ping when it does.**

## What it does

`tools/owner_reminder.py` runs the read-only ritual reads (`feed_forensics.py`,
`handoff_check.py`, `live_readiness.py`) and decides whether the next step needs the
**owner** or the **host**. `tools/autosync.sh` (phase 4g) runs it every 3 h and:

- shows the one-line verdict in every digest (`👤 owner reminder: ...`), advisory only;
- when the line says **NEEDS YOU**, adds it to the incident block so Telegram sends
  **immediately** (buzz, not silent) instead of waiting for the 12 h routine clock.

**Only autosync sends Telegram** (same rule as `tools/box_alert.py`). This tool never
sends, holds no Telegram secret, places no order, imports no engine module, and never
writes `trades.csv` / `status.json` / `forward_test_log.csv`. The only file it writes
is its own dedupe state (`owner_reminder_state.json`, git-ignored).

## When you get pinged

**Urgent (immediate, 24 h cooldown per reason-set):**
- **Feed:** `BOTH FEEDS DOWN` holes in the trailing 14 d — host/terminal investigation
  needed (EXECUTION-PLAN §6 rule 1: feed first, no judgement on bad data). Exposed
  trades are named (not judgeable).
- **Handoff STALE:** a session refresh is overdue (agent-fixable, but you should know
  if it persists; the digest's 📝 line alone is advisory and easy to miss).

**Standing (weekly, 7 d cooldown — always true until you/host act):**
- **A2:** new $0.57 pre-registration + host-flat verification (Option B, 2026-12-06).
  Cannot deploy under the lapsed registration.
- **B5:** DEMO-account evidence + 48 h run (host/operator only).
- **LIVE gate MANUAL:** `cost_model`, `demo_evidence`, `edge_evidence` (gate CLOSED).

**Resolved, not pinged:** A8 manual pressure/hold definition confirmed 2026-12-13. Remaining ≥100 matched-observation requirement is data collection, not an owner decision. See `docs/ANALYSIS-2026-12-13-a8-manual-pressure-hold-rule.md`.

**Silent otherwise:** the same reason-set inside its cooldown reports
`suppressed (cooldown)` in the digest line only — no ping. A *new* reason (e.g. a
fresh feed hole) has a new hash and pings immediately.

Example digest lines:

```
👤 owner reminder: NEEDS YOU (feed, handoff) · LIVE 17 PASS / 0 TODO / 3 MANUAL · paper only
👤 owner reminder: suppressed (same urgent reason-set < 24 h) · LIVE 17 PASS / 0 TODO / 3 MANUAL · paper only
👤 owner reminder: nothing needs the owner · LIVE 17 PASS / 0 TODO / 3 MANUAL · paper only
```

The incident block carries the same line plus *"see docs/OWNER-REMINDER.md"*.
Full detail (which holes, which trades, which docs) is in the tool's `--dry-run`
preview and the linked REVIEW/CHECKLIST docs — the Telegram line is a pointer,
not a judgement.

## What it never does

- No deploy, no `SL_CLEAR_ATR` / `CLEAR15_CUTOVER` / `TRADING_MODE` change, no
  window judgement (SCREEN/PASS/REVERT), no pre-registration sign-off, no LIVE
  arming (G2 stays owner-only). It *reports* blockers; it never clears them.
- No spam: dedupe state + cooldowns. Disable with `GOLD_OWNER_REMINDER=0` in
  `/opt/gold/.env` (no uninstall needed).

## Install (host, one-time)

Nothing to install — autosync already runs it every 3 h. Prove it first:

```bash
cd /opt/gold
python3 tools/owner_reminder.py --dry-run   # preview the message, write nothing
python3 tools/owner_reminder.py --quiet     # the digest line
python3 tools/owner_reminder.py --json      # machine-readable decision
python3 tools/owner_reminder.py --test      # disabled: only autosync sends
```

Optional knobs in `/opt/gold/.env` (defaults shown):

```
GOLD_OWNER_REMINDER=1
GOLD_OWNER_REMINDER_COOLDOWN_H=24
GOLD_OWNER_REMINDER_STANDING_DAYS=7
# GOLD_OWNER_REMINDER_STATE=/opt/gold/owner_reminder_state.json
```

## Reproduction

```bash
python3 tools/owner_reminder.py --dry-run
python3 tools/owner_reminder.py --quiet
cd tools && python3 -m unittest test_owner_reminder -v
python3 tools/smoke_test.py
```
