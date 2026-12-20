# A8 — Manual pressure/hold rule (owner-confirmed)

**Date:** 2026-12-13 · **Status:** CONFIRMED by owner (recommended values accepted; recorded in merged PR #83).

This is an unmeasured manual hypothesis for observation only. It does not change `engine.py`, `trade_filter.py`, `SL_CLEAR_ATR`, `CLEAR15_CUTOVER`, `TRADING_MODE`, or any LIVE gate. `pressure.composite` is collinear with side and remains context, not a separable signal.

## Confirmed definition

- Source: `pressure.composite`; metric: `buy_pct` (0–100); timeframe: `PRESSURE_WINDOW = 60` closed M1 bars.
- Pressure is against BUY at `buy_pct ≤ 42`, and against SELL at `buy_pct ≥ 58`.
- HOLD is permitted only when the adverse pressure is leaning, not hard: BUY `30 < buy_pct ≤ 42`; SELL `58 ≤ buy_pct < 70`; structure is intact; trade remains inside its hard structural stop; and no blackout is active or imminent.
- Void HOLD / take the manual exit (or let the stop stand) if BUY reaches `buy_pct ≤ 30`, SELL reaches `buy_pct ≥ 70`, structure breaks, or the maximum hold expires. Maximum hold is the next scheduled blackout; if none is imminent, four hours from entry.

## Guardrails and evidence

- Never widen or remove the bot's stop. HOLD only means choosing not to manually close early; the structural stop remains the hard backstop.
- Log every eligible event, including non-overrides and losses, in the private §7 observation CSV; timestamp the decision before viewing the recovery path.
- Record post-stop counterfactual mark-outs at +15m, +1h and +4h. These are not wins under bot rules.
- Require at least 100 matched post-stop observations before any exploratory screen. Any later strategy test requires a new dated pre-registration; A8 itself is never an engine gate.

This closes the **definition** blocker only. It does not establish an edge, authorize a strategy change, or open the LIVE gate.
