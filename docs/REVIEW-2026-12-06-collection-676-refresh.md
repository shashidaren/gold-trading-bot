# Review — collection 676, 2026-12-06

## Selection and safety

Session ritual on the checked-in snapshot through 2026-12-04 21:57:01 UTC. This is not a live host check. The plan puts feed incidents first; investigate and report the newly observed shared-feed hole, rather than start a strategy step. A2's registered window never started and its 2026-12-01 date gate lapsed: nothing was judged. Its deployment requires the dated owner decision in `docs/CHECKLIST-2026-12-02-host-actions.md` §1 and contemporaneous host-flat proof. The local snapshot has BUY #1181 open; it cannot establish host state. B5 is host/operator-only and its feed acceptance is not clean. A8's manual rule is undefined; A9/E1 needs a host history dump. No eligible strategy step was performed, no permission inferred, and no runtime, ledger, cost or order change was made.

## Feed finding

`python3 tools/feed_forensics.py --days 14`, run Dec 6 around 10:56 UTC, reports three BOTH FEEDS DOWN intervals within its expected-open rule: Nov 26 19:27–20:55 (88 minutes), Nov 27 19:42–20:55 (73 minutes), and **Dec 4 12:46–13:20 (34 minutes)**. Total 195 expected-open minutes, zero exposed trades. The Nov holiday explanation remains unverified. On Dec 4 the quote CSV continues to record rows marked STALE in the interval; continued logger writes are not fresh ticks. The shared-feed classification does not prove the underlying cause. Inspect host, MT5 terminal, feed and service logs around Dec 4, and obtain broker schedule/logs for Nov 26–27; verify restart durability. Do not silently classify a hole as a closure. A later clean trailing window does not retroactively explain the historical holes. For B5, the literal no-BOTH-FEEDS-DOWN acceptance test must be clean at demo start, followed by the separate-account, separate-directory 48-hour DEMO evidence run. The snapshot ends Dec 4, so it cannot establish present host health.

## Ritual results

- `check_data.py`: 0 failures, 9 warnings; gap-exposed historical trades remain caveated, including #819.
- `handoff_check.py`: STALE (8 problems); machine snapshot refreshed and old §1 archived. Structural guard PASS: n=683, 0 inside level, 81.4% level-bound, median clearance +0.50 ATR, median risk 3.08 ATR. `--era clear15`: NOT STARTED.
- Gap rides: 11 vs registered threshold 2, one stop-through (#815, −$2.77), zero worse exits and zero weekend rides. The prior registered judgment remains closed, not re-judged.
- 1,180 closed (270W/507L/398BE/5TIME); decisive 34.7%; true equity $138.50, engine ledger $155.43, whole-book net −$833.50 at $0.40 round trip. Current old structural-stop era n=683; 38.5% decisive [34.2–42.9], gross −0.010R/trade on pressure's mean-risk scale and −0.026R/trade on equity runway's per-trade-risk scale, era drawdown $207.87. The book remains negative gross. Estimated runway ~246 trades / 18.0 active days, 90% bootstrap 241–5,011 trades with 25% of draws no burn; not a forecast or trigger. No rebaseline.
- `xm_quote_report.py`: 51 complete days / 6 weekends, median spread $0.55; `live_readiness.py`: 17 PASS / 0 TODO / 3 MANUAL, LIVE gate CLOSED. `momentum_regime.py` ran successfully. The registered $0.40 cost is not retroactively changed; any new window requires its own registration at $0.57 per the owner's A6 decision.
- `test_feed_forensics.py`: 13 passed; `test_live_readiness.py`: 25 passed. No code changed.

## Next action and blocker

Investigate the shared-feed incidents and host restart durability, then run B5 only when its feed prerequisite is met. A2 cannot proceed until the owner chooses how to handle the lapsed arm and the host is verified flat at deployment. Do not merge a strategy change or arm LIVE on this evidence.
