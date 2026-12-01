# Review: collection 634, 2026-12-01

Snapshot through 2026-12-01 02:59 UTC; session approximately 04:11 UTC. Paper only; no runtime, strategy, order, ledger or cost-assumption change. This checkout cannot verify the production host.

## Ritual and selection

`check_data.py`: 0 failures, 9 warnings; `check_structural_stop.py`: PASS, zero inside-level stops in 493 post-cutover trades; `live_readiness.py`: 17 PASS / 0 TODO / 3 MANUAL, LIVE gate CLOSED. `check_gap_rides.py`: 10 rides against the registered threshold of 2, one gap through stop, none printed worse, four scratch, no weekend rides; the earlier judgement remains closed. Handoff machine snapshot refreshed from collection 607 to 634.

The book is 1,103 closed (245W/483L/370BE/5TIME), decisive 33.7%, engine ledger $71.22, true equity $54.29, and net −$886.91 at $0.40 round trip. The structural-stop era is n=606, 37.0% decisive, −0.033R/trade gross on the pressure scale, 44.9% SL and $207.87 drawdown. The book is negative before costs: there is no demonstrated costed edge. At $0.40, runway is approximately 76 trades / 5.9 trading days; at $0.57 diagnostic cost, approximately 61 / 4.8. These are uncertain extrapolations, not deadlines. The owner policy remains no rebaseline, even below zero.

A2 is blocked on a contemporaneous verified flat production host, not the checked-in flat status. B5 requires operator/host restart durability and DEMO evidence on a separate data directory. A9/E1 requires a host MT5 history dump; the checked-in `goldbot --compare` has only 7 M15 and 1 H1 trades, too few to judge. A8's manual rule remains undefined. No gated strategy step has been completed; this session's safe work is the refresh and incident clarification. Do not infer that the A5 deadline has judged an experiment that has not deployed. Before any later deployment recheck the signed pre-registration and its date gates.

A6's recorded decision remains: $0.40 is the registered current-window cost, $0.57 round trip is to be specified in the next window's registration from 2026-12-01 21:00 UTC. It does not itself start a window or change tool defaults. No new pre-registration is claimed here.

## Feed: correction and unresolved acceptance condition

`feed_forensics.py --days 14` reports TWO `BOTH FEEDS DOWN` intervals: 2026-11-26 19:27–20:55 UTC (88 minutes) and 2026-11-27 19:42–20:55 UTC (73 minutes), with zero exposed trades in this snapshot. The quote tick freezes at 19:25 and 19:40 respectively, and price bars also stop. The 26th shows STALE beginning 19:27 and NOOFFSET from 20:07:30; the 27th shows STALE beginning 19:42 and no NOOFFSET. This corrects §2j's compressed description of NOOFFSET immediately after the 26th's last fresh tick.

The Thanksgiving dates suggest holiday early closures, but neither the recorded ticks nor the calendar alone proves the broker's published holiday schedule or that an outage did not occur. Obtain the broker's actual schedule and investigate host/feed logs. The literal registered acceptance test is **not clean** on this snapshot; do not declare B5's feed prerequisite met or silently exempt these intervals. Host durability and the separate 48-hour DEMO test are still required. Older #819 remains not judgeable as documented in the November feed analysis. The trailing end of checked-in data is a collection boundary, not evidence of a current outage.

## Verification

Smoke test passed; `goldbot` unit suite 64 OK; live-readiness 25 OK; live-safety 39 OK (1 skipped); manual-plan 29, manual-desk 35, manual-chart 20, cost-model 19 and feed-forensics 14 OK; volume-spike tests passed. Dashboard-context and readiness-tab tests could not run successfully because Flask is missing in this sandbox; no claim is made about their results on the host. Engine and filter compile. See the tools for full current reports.

## Deployment

This change is documentation only. The documented autosync path collects host data before merging main; engine/filter changes trigger engine restart and smoke gating, while dashboard changes trigger the dashboard path. Do not bypass autosync with a raw pull or hand-edit `/opt/gold`: a future strategy change needs its registered gates, including host-flat verification, and the host merge time establishes its cutover. Host state and current service health were not verified here.
