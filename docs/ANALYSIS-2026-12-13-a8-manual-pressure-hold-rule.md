# A8 — Manual pressure/hold rule (DRAFT, owner to confirm)

**Date:** 2026-12-13 · **Status:** CONFIRMED by owner 2026-12-13 (recommended values accepted)
**Owner action:** this is the owner-side A8 blocker (EXECUTION-PLAN §7). The repo refuses
to invent the owner's trading hypothesis, so these were *recommended* values the owner
reviewed and confirmed. Nothing here changes `engine.py`, `trade_filter.py`,
`SL_CLEAR_ATR`, `CLEAR15_CUTOVER`, `TRADING_MODE`, or any `live_readiness.py` gate.

## Why a rule is needed
EXECUTION-PLAN §7 and the Manual desk both say the manual pressure/hold rule is
**undefined**. `pressure.composite` is already flagged (HANDOFF §8, calibration verdict)
as *collinear with side — context only, not separable*. So this rule is a separate,
**unmeasured owner hypothesis** to be observed and logged — not a signal and not an
engine gate. The hard guardrail from the repo stands verbatim: *"Never widen or remove a
live stop because selected examples later recovered."*

## Recommended definition (proposed)

**Measured metric (repo-native, no new code):**
- `pressure_source` = `pressure.composite` (`tools/pressure_report.py`)
- `pressure_metric` = `buy_pct` (0–100 buy-share of the 5-component composite)
- `pressure_timeframe` = `PRESSURE_WINDOW = 60` closed bars (1-minute bars ≈ 60-min window)

The composite's fixed descriptive bands (from `pressure.py`):
`≥70` up-hard · `≥58` up · `>42` balanced · `>30` down · `≤30` down-hard.

**"Pressure against the trade"** (mirrors the calibration buckets):
- BUY trade → against when `buy_pct ≤ 42`
- SELL trade → against when `buy_pct ≥ 58`

### HOLD trigger — owner MAY choose to hold into the structural stop
(rather than manually exiting early) ONLY when **all** hold:
1. Pressure is *leaning against but not slammed*:
   - BUY: `30 < buy_pct ≤ 42`  (Tape leaning DOWN, not "pushed DOWN hard")
   - SELL: `58 ≤ buy_pct < 70`  (Tape leaning UP, not "pushed UP hard")
2. Setup structure intact — price has **not** broken the engine's floor/ceiling
   / structural invalidation that defines the trade.
3. Trade is still **inside** its hard structural stop (`structstop1.5`); no stop
   violation yet.
4. Not inside a blackout window, and the hold will **not** extend across the next
   scheduled blackout (`pressure.next_blackout`).

### HOLD void → take the exit (or let the structural stop stand) when ANY:
- `buy_pct` enters the "pushed hard against" band → BUY `≤30`, SELL `≥70`
  (confirmed adverse tape — no hold).
- Price breaks the structural invalidation, regardless of pressure.
- **Max hold elapsed:** hard cap = the **next scheduled blackout** (never hold through a
  blackout); if no imminent blackout, cap = **4 hours** from entry.

### Guardrails (non-negotiable, from repo)
- The bot's stop is **NEVER widened or removed.** "Hold" only means the owner chooses
  not to manually close early; the structural stop remains the hard backstop.
- Every eligible event is logged in the §7 private CSV (`manual_observations*.csv`,
  git-ignored) — including non-overrides and losses; decision timestamped **before**
  viewing the recovery path.
- `post_stop_markout_horizons`: `+15m, +1h, +4h` (counterfactual mark-out only, not a
  win under bot rules).
- Require **≥100 matched post-stop observations** before any exploratory screen; then a
  **NEW dated pre-registration** — never an engine gate.

## What this does NOT do
- Does not promote `cost_model`, `demo_evidence`, or `edge_evidence` (those need host
  evidence, not a rule definition — see `docs/EVIDENCE-CHECKLIST-live-gate.md`).
- Does not open the LIVE gate. The LIVE gate stays CLOSED until the owner-only gates
  clear with real evidence.

## Owner to-do (one line)
Reply "A8 confirmed" (optionally with edits to the four HOLD/void values above) and the
blocker can be recorded as defined; the §7 log then starts filling with real observations.
