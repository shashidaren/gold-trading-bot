# State refresh — collection 784, 2026-12-20

Snapshot is the checked-in repository, not a live host check. Bars end 2026-12-18 21:57:06 UTC; usable quotes end 21:59:30. No strategy, runtime, order, ledger or cost change was made. The LIVE gate remains CLOSED.

## Current checks

- `check_data.py`: 0 failures / 9 warnings. Warnings include known duplicate trade numbers and ledger continuity history, one unparsable bar row, price-log gaps, and trades spanning gaps; they are not a clean-feed assertion.
- `handoff_check.py --update`: snapshot advanced from collection 676 to 784; follow-up check is FRESH (0 advisory drift).
- `check_structural_stop.py`: PASS on the deployed structural-stop era, n=847; 0 stops inside levels, 81.1% level-bound, median clearance +0.50 ATR, median risk 3.04 ATR. This is geometry only, not evidence of positive expectancy.
- `pressure_report.py --era structstop`: n=847, decisive WR 38.1% [34.2–42.1], −0.014R/trade on its mean-risk scale; era drawdown $207.87. Existing judgement remains closed.
- `check_gap_rides.py`: 14 post-cutover rides vs registered threshold 2; one reopen crossed the stop (#815, −$2.77), zero exits worse than stop. The registered judgment is closed and is not re-judged here.
- `win_rate_report.py`: 1,344 closed, 310W/577L/448BE/9TIME, 34.9% decisive [31.9–38.1]; whole-book P&L −$397.37 gross before assumed costs.
- `equity_runway.py`: engine ledger $119.55; true equity $102.63; whole-book net −$934.97 at $0.40 round trip; struct-stop era net −0.094R/trade on the runway's median-risk scale. Runway estimates are not deadlines or forecasts.
- `xm_quote_report.py`: 42/14 complete UTC days and 6/2 weekends; median spread $0.55, p95 $0.57. Its latest row is 0.6 hours old at the Saturday check and it reports STALE; the market is closed. This does not verify current host or feed health.
- `live_readiness.py`: 17 PASS / 0 TODO / 3 MANUAL (`cost_model`, `demo_evidence`, `edge_evidence`); LIVE CLOSED.

## Feed incidents — investigate before B5

`feed_forensics.py --days 14` at 2026-12-20 12:35 UTC reports three BOTH FEEDS DOWN intervals, 922 expected-open minutes total:

| UTC | Open minutes | Exposure |
|---|---:|---|
| Dec 7 16:57–20:55 | 238 | SELL #1198 |
| Dec 7 23:10–Dec 8 10:18 | 668 | The same SELL #1198 |
| Dec 14 11:42–11:58 | 16 | None |

The two #1198 intervals are one position, not two distinct trades. Its path/exit is not judgeable. The earlier Dec 4 12:46–13:20 hole (34 open minutes, no exposure) is outside this trailing window but remains unresolved historically. No single-feed-only holes were classified. A shared-feed finding does not establish whether the host, terminal or services stopped.

**Host/operator action:** inspect redacted boot history, `goldbot`, `mt5feed` and quote-service logs for Dec 7–8 and Dec 14; also close the loop on Dec 4 and the Nov holiday intervals using broker schedule/logs. Record what stopped, cause if established, recovery mode, and restart durability. Do not silently classify holes as market closures. Require a fresh, clean trailing-14-day feed check before beginning the 48-hour DEMO test. No host is reachable from this checkout.

## Decisions and next steps

- **A2:** owner Option B from 2026-12-06 stands. The old registration's date gate lapsed before deployment; no PASS/FAIL judgement occurred. Do not deploy under it. A new dated pre-registration at $0.57 round trip ($0.285/side), prospective gates/criteria and single-variable freeze is required before any deployment; verify host-flat state at deploy time. Local flatness is not host evidence.
- **B5:** host-only: first investigate feed incidents and restart durability, then a separate DEMO account + separate data directory 48-hour run. Do not fabricate evidence. Use `docs/DEMO-EVIDENCE-TEMPLATE.md`; genuine completed evidence alone may be recorded as `docs/DEMO-EVIDENCE.md`.
- **A8:** owner confirmed the proposed manual pressure/hold definition on 2026-12-13 (merged PR #83). Definition is recorded in `docs/ANALYSIS-2026-12-13-a8-manual-pressure-hold-rule.md`. It is observation-only; collect ≥100 matched post-stop observations before any exploratory screen. No engine gate or strategy is changed.
- **Research backlog:** A9/E1–E5 remains queued; E1's 365+ day MT5 history dump is a host-side research prerequisite, not evidence of a live edge.
- **G2:** no real-money approval is implied. Positive net expectancy after measured costs on an independent, unchanged forward sample is not demonstrated.

Cost decision remains: $0.40 round trip is historical for the lapsed registration; any new window must prospectively register $0.57. The paper ledger is never rebaselined.

## Verification boundary

No runtime or trading-path code changed. The local handoff is FRESH after snapshot update. Data and quote checks describe only the checked-in snapshot and cannot prove present host health, broker schedule, DEMO execution, or restart durability.
