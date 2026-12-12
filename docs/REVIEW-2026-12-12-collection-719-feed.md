# Collection 719 — feed incident review, 2026-12-12

Execution plan §6 rule 1 takes precedence. **B5 feed acceptance is not clean.** No window judgment, parameter change, ledger correction, deployment or order. The checkout (`37ef70d`) ends at Dec 11 21:57:05 UTC for bars and 21:59:30 for usable quotes.

## Three intervals, one exposed trade

`python3 tools/feed_forensics.py --days 14` on Dec 12 reports 940 expected-open minutes with neither feed available (±2 min tolerance). No single-feed holes were reported.

| UTC, December 2026 | Open minutes | Exposure |
|---|---:|---|
| 04 12:46–13:20 | 34 | None |
| 07 16:57–20:55 | 238 | SELL #1198 |
| 07 23:10–08 10:18 | 668 | Same SELL #1198 |

The reminder repeats #1198 because the scheduled 20:55–23:10 exclusion splits one continuous gap. `trades.csv` records one entry Dec 7 16:22:05 and exit Dec 8 10:20:43, the first bar back after 16:55:05. **The path and exit are not judgeable.** Preserve the row for accounting, not as evidence of execution quality. The scheduled-closure count is separate: `check_gap_rides.py` classifies this gap as an outage.

On Dec 4 the logger kept writing stale ticks (e.g. 12:50 UTC, tick age 408 s). In contrast, `xm_data/quotes-2026-12-07.csv` ends at 16:54:30 and `quotes-2026-12-08.csv` starts at 10:20:30 (`LATE`), 1,046 minutes apart. Missing rows cannot establish whether the host, services or terminal stopped. Keep the two incidents separate until host evidence explains them.

## Next action — host operator

Check boot history, service logs, terminal connectivity and broker schedule for both periods. On the host, use the installed unit names, for example:

```sh
journalctl --list-boots --utc
journalctl --utc -u goldbot -u mt5feed -u mt5quotes -u mt5quotes-gold --since '2026-12-04 12:35 UTC' --until '2026-12-04 13:30 UTC'
journalctl --utc -u goldbot -u mt5feed -u mt5quotes -u mt5quotes-gold --since '2026-12-07 16:45 UTC' --until '2026-12-08 10:30 UTC'
```

Report only redacted findings: what stopped, cause if known, whether recovery was automatic, and evidence of restart durability. Require a clean trailing 14-day check before the separate 48 h DEMO run. The captured account spec is REAL, not DEMO evidence.

## Session checks and decisions

- `check_data.py`: 0 failures, 9 warnings including 16 trades across price gaps. `handoff_check.py`: stale (+75 closes); refreshed snapshot and prose.
- `check_structural_stop.py`: PASS, 0 inside levels in 758 era trades. `check_gap_rides.py`: 12 scheduled rides vs threshold 2. Neither reopens a prior judgment.
- `pressure_report.py --root .`: recorded era 38.3% decisive, −0.011R gross per trade on mean-risk scale, descriptive only. `xm_quote_report.py`: 55 complete days, 7 weekends, $0.55 median spread.
- `live_readiness.py`: 17 PASS / 0 TODO / 3 MANUAL (cost, DEMO and edge evidence). LIVE closed. `owner_reminder.py --dry-run` is a preview, not a Telegram send.
- [Option B](REVIEW-2026-12-06-a2-window-decision.md) stands. After feed resolution, A2 needs a new prospective $0.57 round-trip registration and host-flat verification at deployment. Local flatness is not proof. A8 still needs the owner's pressure metric, timeframe, trigger and maximum hold/exit rule; it does not block incident investigation.
