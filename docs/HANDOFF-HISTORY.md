## Replaced 2026-12-20 — HANDOFF §1 as of 2026-12-06 (collection 676)

## 1. Where things stand (2026-12-06, collection 676; data through 2026-12-04 21:57 UTC)

**Paper only:** `TRADING_MODE = FORWARD_TEST`; LIVE gate CLOSED (17 PASS / 0 TODO / 3 MANUAL). `SL_CLEAR_ATR = 0.5`, `CLEAR15_CUTOVER = None`; the 1.5 window never started and its date gate lapsed without a judgment. The owner chose option B: no deployment under the lapsed registration; a new dated registration at $0.57 round trip and contemporaneous host-flat verification are required. See `docs/REVIEW-2026-12-06-a2-window-decision.md`. The checkout itself shows BUY #1181 open, not evidence of current host status. No rebaseline ever.

**Book:** 1,180 closed (270W/507L/398BE/5TIME), 34.7% decisive, engine ledger $155.43, true equity $138.50, net −$833.50 at $0.40 round trip. Existing structural-stop era n=683, 38.5% decisive [34.2–42.9], gross −0.010R/trade (pressure report's mean-risk scale; −0.026R on equity runway's per-trade-risk scale), drawdown $207.87. Geometry PASS: 0 inside level, 81.4% level-bound, +0.50 ATR median clearance, 3.08 ATR median risk. Gap rides 11/2 REACHED; old judgment remains closed. Book is negative before costs; no demonstrated edge. Runway ≈246 trades / 18.0 active trading days (90% bootstrap 241–5,011; 25% of draws no burn); not a deadline.

**Feed:** trailing 14-day forensics reports three BOTH FEEDS DOWN intervals: Nov 26 19:27–20:55 (88 min), Nov 27 19:42–20:55 (73 min), and Dec 4 12:46–13:20 (34 min); 195 expected-open minutes, no exposed trades. Cause not established; B5's literal no-hole condition is not clean. Dec 4 quote rows continue but are STALE, so logger activity is not fresh quote evidence. Request host/feed logs and broker schedule; do not exempt intervals without evidence. Quote sample 51/14 complete days and 6/2 weekends, median $0.55. #819 remains unjudgeable.

**Next:** resolve the feed incident and demonstrate host restart durability, then B5's separate DEMO 48-hour evidence run when its feed precondition is met. A2 additionally needs a new dated pre-registration and verified flat host; option B is recorded in `docs/REVIEW-2026-12-06-a2-window-decision.md`. See `docs/REVIEW-2026-12-06-collection-676-refresh.md`. No strategy, cost, order, or ledger changes; $0.57 is required in any next-window registration, not a retroactive edit.

# HANDOFF-HISTORY — dated session archaeology (append-only)

`docs/HANDOFF.md` §1 holds the **current** state. This file holds the dated blocks §1 replaced, newest
first. **Nothing here is current:** numbers are as of the date on the block, and every conclusion that
still matters has been carried forward into HANDOFF §1/§4/§5/§6 or a dated `REVIEW-`/`ANALYSIS-` doc.

**Read it when** you need the *why* behind a live rule or the full record of an incident — never for
numbers. For sessions before 2026-10-05, `archive/PROJECT_LOG.md` is the changelog of record.

**Add to it** by appending at the top with a dated `## ` heading, moving the block out of HANDOFF §1 in
the same commit (HANDOFF §11 rule 5). Never edit a historical block to change a conclusion — write a new
block or a REVIEW instead; that is what makes this file trustworthy. (Created 2026-10-15, when §1 was
223 lines and 92% of it was history no session had pruned.)

## Replaced 2026-12-02 — HANDOFF §1 as of 2026-12-01 (collection 634)

### Where things stand (as of **2026-12-01 — collection 634; data through 2026-12-01 02:59 UTC**)

**Paper only:** `TRADING_MODE = "FORWARD_TEST"`; LIVE gate CLOSED (17 PASS / 0 TODO / 3 MANUAL). No strategy, runtime, cost, or ledger change. `SL_CLEAR_ATR = 0.5`, `CLEAR15_CUTOVER = None`; A2 requires a contemporaneous flat-host check. A local flat status is not host proof. No rebaseline ever; let the paper counter go negative.

**Book:** 1,103 closed (245W/483L/370BE/5TIME), decisive 33.7%, engine $71.22, true equity $54.29, net −$886.91 at $0.40 round trip. Era n=606, 37.0% decisive, gross −0.033R/trade (pressure scale), drawdown $207.87. Book negative before costs; no demonstrated edge. Estimated runway ~76 trades / 5.9 trading days at $0.40; ~61 / 4.8 at $0.57 diagnostic, highly uncertain. Structural stop check PASS, gap rides 10/2; prior judgement remains closed.

**Feed:** trailing 14-day forensics reports two BOTH FEEDS DOWN intervals, Nov 26 19:27–20:55 and Nov 27 19:42–20:55 UTC, 0 exposed trades. The dates suggest holiday early closes but broker schedule and host logs have not been verified; the literal B5 no-hole test is **not clean**. Investigate before treating the prerequisite as satisfied. Earlier statements that this test is clean are historical. #819 remains not judgeable. See `docs/REVIEW-2026-12-01-collection-634-refresh.md` for evidence and correction.

**Next:** A2 requires verified flat host; B5 requires feed acceptance, host restart durability and DEMO evidence in a separate data directory. A9/E1 needs a host MT5 history dump; current M15/H1 samples are too small. A8 needs the owner's manual-rule definition. No gate has been bypassed. Cost decision: $0.40 remains the registered current-window yardstick; $0.57 for the next window from 2026-12-01 21:00 UTC must be registered before its first trade. Do not infer the pending experiment has started or been judged.

## Replaced 2026-12-01 — HANDOFF §1 as of 2026-11-27 (collection 607)

### Where things stand (as of **2026-11-27 — collection 607; log through 2026-11-27 17:59:02 UTC; reversal-before-TP audit + Track-A enhancement backlog; market closed; no open paper trade**)
**Stance:** paper-only. `TRADING_MODE = "FORWARD_TEST"`; no real order was placed and the LIVE gate is still **CLOSED**. Stop geometry remains **`SL_CLEAR_ATR = 0.5`**; the owner-signed `structstop1.5` pre-registration is still **not deployed**. `RR_TARGET = 1.5`, `BE_TRIGGER_R = 0.75`, `MAX_HOLD_MINUTES = 240`, the 30-min entries-only gap guard, and the B2/B3/B4 LIVE-path work are unchanged. **No code, strategy parameter, cost assumption, or ledger row changed this session (docs/planning only).** The registered **$0.40 cost assumption ($0.20/side) stays binding** through `2026-12-01 21:00 UTC`.

**The book:** **1,079 closed** (241W/474L/360BE/4TIME; **33.7% decisive [30.3–37.3]**; scratch 33.4%), engine ledger **$94.68**, true equity **$77.74** (drift $16.94), gross **−$422.26 (−$0.391/t, −0.075R/t)**, net **−$853.86 (−0.152R/t)** at the registered **$0.40** round trip (diagnostic only: **−$1,037.25** at the modelled all-in **$0.57**). Log 83,215 bars through `2026-11-27 17:59:02 UTC`; no open trade (`next_trade_num: 1080`). Last 100 (`#980..#1079`): `29W/39L/31BE/1TIME` (`42.6% dec`, `+$40.30` gross / `+$0.30` net at $0.40 — sampling variance inside one month). `check_data.py`: **0 fail / 9 documented warnings**; the machine snapshot in this file is **FRESH** after `--update`. The paper ledger remains an unedited counter; the signed policy remains **"no rebaseline ever — let it go negative"** (runway ≈ **112 trades / ~8.5 trading days** at $0.40, or diagnostic **~90 trades / ~6.8 days** at $0.57; 90% CI 108–1675).

**Open experiment (observation only):** structural-stop era **`n=582`** (156W/263L/160BE/3TIME), decisive **37.2% [32.7–42.0]**, gross **−$103.45** (**−0.028R/trade** pressure-report scale; **−0.049R/t** runway scale), SL/day **5.98**, SL share **45.2%**, scratch **27.5%**, average SL **$6.22**, era DD **$207.87**. `BUY` (`n=246`) **33.3% / −$195.24 gross** vs `SELL` (`n=336`) **40.0% / +$91.79 gross** inside a **−$837/oz** gold decline (`$4,373.88 → $3,646.52`). Geometry guard **PASS**: 0 stops inside level, 81.6% level-bound, +0.50 ATR median clearance, 3.09 ATR median risk. The bar card reads B1/B2/B3/C1/C2/A4/A5 **OK** and both revert triggers (R4 ≤ −0.20R, R5 > 2.2× avg SL) are **clear**. The 10-19 judgement is closed; its lapsed n=150 arm is not reopened by later data. **No demonstrated edge after costs — the book is negative before costs.**

**Gap rides:** registered count **9** (threshold 2), 1 reopen gapped through the stop (`#815 −$2.77`), **0** exits worse than the stop, 4 scratch stops, **0** weekend rides — recorded, not re-judged; the §7 judgement stays closed. The broker's daily break remains **`21:58→23:00` UTC** (`derive_daily_closure()`).

**A6 cost decision (unchanged, 2026-11-22):** **$0.40 round trip ($0.20/side) stays registered for the CURRENT `structstop1.5` window** — `PREREG-2026-10-26` §C override fires only above **$0.70** vs measured all-in **$0.57**. **$0.57 round trip ($0.285/side) applies to the NEXT window from `2026-12-01 21:00 UTC`** (`docs/REVIEW-2026-11-22-a6-cost-decision.md`, `docs/ANALYSIS-2026-11-22-a6-all-in-cost-model.md`).

**Feed & Thanksgiving early close (`feed_forensics.py --days 14`):** flags **1 entry: `2026-11-26 19:27 → 20:55` (88 open min, 0 exposed trades)**. Checking `xm_data/quotes-2026-11-26.csv` confirms live ticks through `19:24:30` then `NOOFFSET` through `23:00:00` — the **2026-11-26 US Thanksgiving early market close**, outside `xm_quote_report.in_closed_window()`'s regular `20:55–23:10` rule, with **zero trades affected**. The three November outages (11-04/05/06; `#819` open and not judgeable) remain historical (`> 14 d` old). Host restart durability and the 48 h DEMO run remain operator actions.

**Cost and clock:** quote coverage **42/14 complete UTC days and 5/2 weekends** — sample long met. Spread-only measured round trip **$0.55** mean/median on **501** matched trades, p90 $0.57 (`88,505` fresh EU-DST rows, 100.00% fit). Spec `2026-11-27 14:27:56 UTC`: **REAL**, 1:1000, build 6230, **IOC only**, min 0.01 / step 0.001 / max 50, spread 55 pts, swap long −69.5 / short +15.07 points.

**NEW 2026-11-27 — Reversal-before-TP empirical audit & Track-A enhancement backlog (`docs/ANALYSIS-2026-11-27-reversal-pain-points.md`, `docs/EXECUTION-PLAN.md` §2j / §3 A9).** Audited why both automated and manual trades run into profit and reverse before TP on collection 607:
1. **Pathwalk (`n=582`):** **54.3%** (`316/582`) hit `+0.75R` and armed BE (`62.2%` printed `>=+0.50R` on M1 bars), yet **50.6%** (`160/316`) reversed to `$0` BE (`48.1%` had printed `>=+1.00R`); **52.5%** (`138/263`) of SLs hit `>=+0.25R` first and `25.1%` snapped back to entry ≤15m (`87.9%` hit TP within 24h), while `34.6%` of TPs endured `>=0.50R` MAE. No-ratchet R:R sweeps (`0.75..2.00`) track coin-flip `1/(1+RR)` (`55.3%..33.9%`).
2. **`structstop1.5` grown-sample update (`n=482`):** cooled from Oct 25's `43.1% / −0.000R` (`n=163`) to **`39.3% dec / −0.004R` (`+$3.60`) gross, `−0.061R` (`−$189.20`) @ `$0.40`, `−0.085R` (`−$271.14`) @ `$0.57`**. Still clears `0.5 ATR`, so G1/A2 holds, **but stop widening alone will not make M1 profitable**.
3. **BE ratchet re-opened for post-`2026-12-01` planning (`n=599` vs `474`):** turning BE off adds **`+$245.51` net (`+$0.034R/t`) at `$0.40`** (`+$266.76` at `$0.57`) with **45% lower DD (`$222.7` vs `$404.0`)** mainly by ending `BE`→cooldown-clear churn (`−125` trades), and raises `structstop1.5` (`n=396`) by `+$0.041R/t` (`−$15.65` @ `$0.40`; `BE=1.0R` `+$2.50` @ `$0.40` / `−$71.28` @ `$0.57`). Every M1 variant still reads negative R/t after costs.
4. **Inert M1 level test, macro bias, `16:00–17:59 UTC` chop:** `FLOOR_BUFFER_PCT=0.0020` (`~3.1–4.5 ATR`) passes ~80–89% of bars (`74–75%` of M1 box breaks revert ≤15m); `16:00–17:59 UTC` went `18.6% dec / −$152.65` across both `0.75R` eras (`BUY 10.3% dec`).
5. **Queued in `EXECUTION-PLAN.md` §3 as `A9 (E1–E5)`:** **E1** offline MT5 M1 history dump (`mt5_history_dump.py` → `history_to_log.py` → `goldbot --bars`) for large-N `M15`/`H1` validation (`cost 2.3–3.6%` of 1R vs M1 `9–14%`; currently only `7`/`1` trades on the 88-day log); **E2** single-variable post-`2026-12-01` pre-registration candidate on `BE_TRIGGER_R` / cooldown-leak closure costed at `$0.57` RT; **E3** queued `0.25 ATR` level test (`PREREG-2026-10-15`); **E4** large-N OOS screens (`16:00–17:59 UTC`, HTF alignment); **E5** manual H1/H4 (`1R >= 10× cost`, `1:1–1:1.25` targets, no `<0.75R` ratchet) guardrails for A8.

**Engine + readiness:** `live_readiness.py` = **17 PASS / 0 TODO / 3 MANUAL; LIVE GATE CLOSED** — unchanged. No engine/filter/dashboard code modified (`SL_CLEAR_ATR = 0.5`, `BE_TRIGGER_R = 0.75`, `$0.40` cost untouched).

**Next queue:** **B5** remains the next open Track-B step and is a **host/operator action** (DEMO evidence + 48 h run + restart durability). **A2** awaits a verified flat host. **A6**'s `$0.57` cost floor starts `2026-12-01 21:00 UTC`. **A8** awaits the owner's manual rule + `>=100` §7 observations. **A9 / E1** (host MT5 history dump for large-N `M15`/`H1` `goldbot` testing) is the top offline research preparation item. Follow `docs/EXECUTION-PLAN.md`.
### Definitions (binding)

| Term | Meaning |
|------|---------|
| **Decisive WR** | TP / (TP + SL). **Excludes** BE and TIME. |
| **BE exit** | Scratch: SL was ratcheted to entry; P&L ≈ $0. Neutral for WR, cooldown, daily breaker. |
| **TIME exit** | Max-hold close (`MAX_HOLD_MINUTES`). Neutral bucket like BE (own counter; excluded from decisive WR; ignored by SL streak / daily breaker). |
| **0.75R era** | Entries with `Entry_Time ≥ 2026-09-15 06:00 UTC` (PR #9 deploy). |
| **Max-hold era** | Entries after max-hold deploy (~2026-09-21 06:00 UTC autosync). **No counter reset** — falsification bar stays on the whole 0.75R book. |
| **Ratchet geometry** | Reconstruct original SL/TP from `ATR_At_Entry` when `Stop_Loss == Entry_Price` (never key only on `Exit_Reason == "BE"` — some TPs also show that geometry). |
| **R/trade (Rmult)** | `Profit ÷ actual risk`. Actual risk = \|Entry − Stop\|, recovered from the **reward leg** (`\|TP − Entry\| ÷ 1.5`) on rows whose stop was ratcheted to entry — never from `Exit_Reason == "BE"` alone. `tools/strategy_lab.py` and `tools/win_rate_report.py` both do this. **Backward-compatible:** before 2026-10-05 the engine always set risk = 2·ATR, so `Profit ÷ (2·ATR_At_Entry)` gives the identical number on every historical row (that was the definition used in REVIEW-2026-10-05); the two only diverge once `SL_CLEAR_ATR` can bind. |
| **Structural stop / level-bound** | The stop is set by the 20-bar level rather than by `ATR_SL_MULT·ATR` (replay share under the new rule: **80.2%**). Checkable on any era with `tools/check_structural_stop.py`. |
| **Clearance** | ATR by which the stop sits BEYOND the tested level (positive = the level must break for the stop to print). Pre-2026-10-05 median was **−0.42 ATR** (i.e. inside, stop fires on a retest); the rule requires ≥ 0 always and ≥ `SL_CLEAR_ATR` when level-bound. |
| **Session band** | Entry hour in UTC: "Asia/rollover" = 23:00–06:59; "London/NY" = 07:00–22:59. Named 2026-10-05 §5a; **downgraded later the same day** — costed/cascade-aware replay shows the gap collapses from 0.268R to 0.085R once the stop is structural (it was a proxy for stop geometry). Never a live gate. |
| **Struct-stop era** | Entries ≥ **2026-10-06 03:00 UTC** (`strategy_lab.LIVE_CUTOVER` — the autosync deploy time; the 10-05 21:00 in older text was the plan, corrected 10-13). A real isolation window (the rule changed), unlike the max-hold deploy which did not reset the counter. Judge per `docs/ANALYSIS-2026-10-05-stop-loss-geometry.md` §7 at n≥100; n<60 is not a result in either direction. |


## Replaced 2026-11-27 — HANDOFF §1 as of 2026-11-26 (collection 598)

### Where things stand (as of **2026-11-26 — collection 598; log through 2026-11-26 14:59 UTC; manual-trading support added (🤝 Manual Trade + 🧾 Manual desk); no open paper trade**)

**Stance:** paper-only. `TRADING_MODE = "FORWARD_TEST"`; no real order was placed and the LIVE gate is still **CLOSED**. Stop geometry remains **`SL_CLEAR_ATR = 0.5`**; the owner-signed `structstop1.5` pre-registration is still **not deployed**. `RR_TARGET = 1.5`, `BE_TRIGGER_R = 0.75`, `MAX_HOLD_MINUTES = 240`, the 30-min entries-only gap guard and the B2/B3/B4 LIVE-path work are unchanged. **No strategy variable changed this session.** The registered **$0.40 cost assumption is also unchanged** — deliberately, per the A6 decision below.

**The book:** **1,064 closed** (236W/470L/354BE/4TIME; **33.4% decisive [30.0–37.0]**), engine ledger **$75.18**, true equity **$58.25**, net **−$867.35** at the registered $0.40 round trip (diagnostic only: **−$1,048.14** at the modelled all-in $0.57). Log 81,815 bars through `2026-11-26 14:59:08 UTC`; no open trade (`next_trade_num: 1065`). `check_data.py`: **0 fail / 9 documented warnings**; the machine snapshot in this file is **FRESH** after `--update`. The paper ledger remains an unedited counter; the signed policy remains **"no rebaseline ever — let it go negative."**

**Open experiment (observation only):** structural-stop era **n=567** (151W/259L/154BE/3TIME), decisive **36.8% [32.3–41.6]**, gross **−0.034R/trade** (pressure-report scale), SL/day **6.02**, SL share **45.7%**, scratch **27.2%**, average SL **$6.20**, era DD **$207.87**. Geometry guard **PASS**: 0 stops inside level, 81.7% level-bound, +0.50 ATR median clearance, 3.10 ATR median risk. The bar card reads B1/B2/B3/C1/C2/A4/A5 **OK** and both revert triggers (R4 ≤ −0.20R, R5 > 2.2× avg SL) are **clear**. The 10-19 judgement is closed; its lapsed n=150 arm is not reopened by later data. **No demonstrated edge after costs — the book is negative before costs** (gross −$441.75, `tools/cost_model.py`).

**Gap rides:** registered count **9** (threshold 2), 1 reopen gapped through the stop, **0** exits worse than the stop, 4 scratch stops, **0** weekend rides — recorded, not re-judged; the §7 judgement stays closed. The broker's daily break remains the observed **`21:58→23:00` UTC** schedule adopted **2026-11-02**, and `derive_daily_closure()` follows it from the price log on its own.

**A6 cost decision (unchanged, 2026-11-22):** **$0.40 round trip ($0.20/side) stays the registered cost for the CURRENT `structstop1.5` window** — the pre-registration's own §C override fires only above **$0.70** and the measured all-in is **$0.57**, so re-costing mid-window would be the banned post-outcome re-cost. **$0.57 round trip ($0.285/side) becomes the yardstick for the NEXT window from 2026-12-01 21:00 UTC** and must be written into that pre-registration *before* its first trade. Practical rule: no net reading is re-stated at $0.57 as if it were the bar; it appears only as a diagnostic and a documented sensitivity. Tool defaults are unchanged (`--cost 0.20`/side, `--spread 0.40`). Evidence: `docs/REVIEW-2026-11-22-a6-cost-decision.md`, `docs/ANALYSIS-2026-11-22-a6-all-in-cost-model.md`.

**Feed: the trailing 14-day acceptance test is CLEAN on checked-in data (NEW 2026-11-26).** `python3 tools/feed_forensics.py --days 14` reports **no hole of 10+ expected-open minutes**; bars run to `14:59:08` and fresh quotes to `14:59:30` (lag 0.4 min). The three November `BOTH FEEDS DOWN` outages (11-04 676 open min, 11-05 26 min with **#819 BUY open**, 11-06 425 min) are now older than 14 days and stay historical; **#819 is still not judgeable on bar data**. This **meets B5's registered data precondition on this snapshot** but is **NOT host proof**: restart durability must still be verified by the operator and the 48 h DEMO run is the real test. `readiness.py`'s blockers and the `demo` timeline row say exactly this. Also note: this clone's last bar is ~1 h behind the session clock, so a freshness check here prints STALE — that is the **collection boundary**, not a host outage (the 11-06 mistake, corrected by `docs/ANALYSIS-2026-11-22-feed-holes-november.md`).

**Cost and clock:** quote coverage **41/14 complete UTC days and 5/2 weekends** — sample long met. Spread-only measured round trip **$0.55** mean/median on **486** matched trades, p90 $0.57, max $1.66 at a weekly open. Broker offsets +2h/+3h, EU rule fits 100.00% of 85,694 rows. Spec re-captured `2026-11-26 13:57:01 UTC`: **REAL**, 1:1000, build 6230, **IOC only**, volume min 0.01 / step 0.001 / max 50, spread 56 pts, swap long −69.5 / short +15.07 points.

**NEW 2026-11-26 — manual-trading support (`docs/MANUAL-TRADING.md`, display-only).** The owner asked for anything that helps while trading by hand. Shipped: **`manual_plan.py`** (read layer, stdlib only, **no engine import**, writes nothing) + **`tools/manual_trade.py`** (CLI) + the dashboard's **🤝 Manual Trade** tab (`?tab=manual`) + **39 hermetic tests** + **smoke Scenario AE (main)**. It answers the four questions the bot never did: the **structural stop on YOUR entry** and the dollars that makes 1R, **cost as a share of 1R** with the **break-even decisive WR** it implies, a **lot-size table snapped DOWN onto the broker's own captured grid** (a size under `volume_min` is refused, never raised), and the **daily-break clock** (open / guard / closed / unknown) that prices the gap risk a manual stop cannot survive (#815 reopened $2.77 **through** its stop; #95 printed a TP off a price that never traded). Plus the **private §7 observation journal** (`--log-decision`, host-local JSONL; refuses to write inside the checkout, refuses credential-shaped fields, `--journal-summary` counts only). The **deploy gate is unchanged** — `manual_plan.py` is in `DASH_CHANGED`, so it restarts the **dashboard**, never the engine. Nothing here is a signal: every card carries the measured no-edge footer (0 of 8 box cells; ~74% of breaks close back inside in 15 min; book negative at $0.00), and the bot's own gate count is attached as **context, never a veto**. The daily-break mirror is the one deliberate duplication of engine logic and **Scenario AE pins it to `engine.derive_daily_closure()` on the live log**. A second, complementary **🧾 Manual desk** tab (`?tab=desk`) and the bot's open-paper-trade chart overlay were integrated from the parallel session; see below and `docs/ANALYSIS-2026-11-26-manual-desk.md`.

**This session's changes — two complementary, display-only manual-trading aids (A8-supporting; no bot behaviour change).** Owner ask: *"…when we are also manually trading, please help include anything that can be helpful."* New `manual_desk.py` (stdlib-only, no engine import, no writes) compiles one JSON-safe brief: the bot's **open paper position** (entry/SL/TP/ratchet/240-min time stop), an 8-row **conditions checklist** read back from the engine's own gates (feed, ATR, direction-aware blackouts, cooldown, breaker, closed market, spread-as-%-of-R, one-position), the **cost/break-even arithmetic** (40% uncosted at 1:1.5, 42.67% at $0.40, 43.65% with ~27% scratches) with **$0.40 pinned as binding** and $0.57 deferred, a **cost ruler**, and the **private §7 observation template** (23 fields, header only — `manual_observations*.csv` is git-ignored). New CLI `tools/manual_desk_report.py` (`--root`, `--json`, `--template`) and dashboard tab **`?tab=desk`** (🧾 Manual desk), distinct from main's 🤝 Manual Trade tab (`?tab=manual`). The deferred Chart-tab item is closed: `chart.view(extra_levels=…)` now draws the bot's open paper trade as white entry / rose stop / emerald target lines, off-range prices pinned, never merged with box levels; `chart_context()` caches on the open-trade signature. The verdict is conditions only — **never buy/sell, never a signal, never a gate** — and the owner's manual pressure/hold **rule is still undefined (A8 blocker)**: no rule was coded or judged. `tools/autosync.sh` restarts the dashboard (not the engine) for BOTH `manual_plan.py` and `manual_desk.py`. Evidence: `docs/ANALYSIS-2026-11-26-manual-desk.md`.

**Engine + readiness:** `live_readiness.py` = **17 PASS / 0 TODO / 3 MANUAL; LIVE GATE CLOSED** — unchanged by this session. The three MANUAL items remain the cost model (analysis + owner decision done; promotion needs demo fills or a broker statement), DEMO-account evidence (B5, host/operator — a new DEMO-EVIDENCE.md, not yet created) and independent edge evidence. Tests after integrating both sessions: `test_manual_plan.py` **39**, `test_manual_desk.py` **29**, `test_manual_chart.py` **35**, `test_dashboard_context.py` **20**, `test_readiness_tab.py` **16**, smoke **A–AF PASSED** (main Scenario AE 8 checks + new Scenario AF 10 checks), plus the existing LIVE-path/cost/feed suites and `goldbot` 64 — all green; `check_data` 0 fail / 9 warn; `handoff_check` FRESH. **No `engine.py` / `trade_filter.py` / paper-path / LIVE-order-path function was modified**; a green scorecard is a code check and **never** permission for G2.

**Next queue:** **B5** is the lowest-numbered open Track-B step and is a **host/operator action** (DEMO-account evidence + 48 h stable run), now with its **data precondition met on the checked-in 14-day window** but host restart durability still unverified. **A2** independently awaits a verified flat-host window. **A6's** next action (write $0.57 into the next window's pre-registration) cannot happen before 2026-12-01. **A8** awaits the owner's definition of the manual pressure/hold rule; its private observation tool now exists and needs ≥100 matched post-stop rows before any exploratory screen. Remain paper-only. For the complete queue and ritual, follow `docs/EXECUTION-PLAN.md`.

## 2026-11-26 — parallel-session merge note (both sessions replaced the SAME §1)

Two parallel 2026-11-26 sessions refreshed HANDOFF §1 from the same 2026-11-22 state: main's PR #72 landed the 🤝 Manual Trade aid, and this branch added the 🧾 Manual desk / open-paper-trade chart overlay. To keep this file append-only and non-duplicated, **only ONE copy of the replaced 2026-11-22 §1 block** is archived below (main's). The current combined state — both display-only aids, collection 598, B5's trailing 14-day feed data precondition met — lives in `docs/HANDOFF.md` §1 and the two dated analysis docs. No historical conclusion below was rewritten.

## Replaced 2026-11-26 — HANDOFF §1 as of 2026-11-22 (collection 564)

### Where things stand (as of **2026-11-22 — collection 564; log through 2026-11-20 21:57 UTC; A6 cost decision recorded; no open paper trade**)

**Stance:** paper-only. `TRADING_MODE = "FORWARD_TEST"`; no real order was placed and the LIVE gate is still **CLOSED**. Stop geometry remains **`SL_CLEAR_ATR = 0.5`**; the owner-signed `structstop1.5` pre-registration is still **not deployed**. `RR_TARGET = 1.5`, `BE_TRIGGER_R = 0.75`, `MAX_HOLD_MINUTES = 240`, the 30-min entries-only gap guard and the B2/B3 broker-side management/reconciliation are unchanged. **No strategy variable changed.** The registered **$0.40 cost assumption is also unchanged** — see the A6 decision below: it is *deliberately* unchanged, not overlooked.

**The book:** **998 closed** (219W/440L/336BE/3TIME; **33.2% decisive [29.7–36.9]**), engine ledger **$90.55**, true equity **$73.61**, net **−$825.59** at the registered $0.40 round trip and **−$993.90** at the measured all-in $0.57. Log 76,725 bars through `2026-11-20 21:57:03 UTC`; no open trade (`next_trade_num: 999`). `check_data.py`: **0 fail / 9 documented warnings**; the machine snapshot in this file is **FRESH** after `--update`. The paper ledger remains an unedited counter; the signed policy remains **"no rebaseline ever — let it go negative."**

**Open experiment (observation only):** structural-stop era **n=501** (134W/229L/136BE/2TIME), decisive **36.9% [32.1–42.0]**, gross **−0.035R/trade**, SL/day **6.03**, SL share **45.7%**, scratch **27.1%**, average SL **$6.07**, era DD **$207.87**. Geometry guard **PASS**: 0 stops inside level, 81.4% level-bound, +0.50 ATR median clearance, 3.14 ATR median risk. The bar card reads B1/B2/B3/C1/C2/A4/A5 **OK** and both revert triggers (R4 ≤ −0.20R, R5 > 2.2× avg SL) are **clear**. The 10-19 judgement is closed; its lapsed n=150 arm is not reopened by later data. **No demonstrated edge after costs.**

**Gap rides:** registered count **7** (threshold 2), 1 reopen gapped through the stop, **0** exits worse than the stop, 3 scratch stops, **0** weekend rides — recorded, not re-judged; the §7 judgement stays closed. The broker's daily break remains the observed **`21:58→23:00` UTC** schedule adopted **2026-11-02** (offset unchanged at `+7200 s`), and `derive_daily_closure()` follows it from the price log on its own.

**A6 DECIDED 2026-11-22 — `$0.40` stays registered for THIS window; `$0.57` applies from the NEXT.** The all-in cost model (spread **$0.55 OBSERVED** on 420 joined trades; swap **−$2.66 COMPUTED**, both-sided; slippage $0.02 and commission $0.00 **ASSUMED, unobservable from a quotes CSV**) measures **≈$0.57** round trip. The owner adopted the recommendation: **$0.40 round trip ($0.20/side) remains the registered cost for the current `structstop1.5` window** because the pre-registration's **own** §C cost-override clause fires only above **$0.70**, and $0.57 does not reach it — swapping the number mid-window would be exactly the post-outcome re-cost that `docs/EXECUTION-PLAN.md` rules 1 and 2 and the pre-registration's freeze rule ban. **$0.57 round trip ($0.285/side) becomes the registered yardstick for the NEXT window from 2026-12-01 21:00 UTC** and must be written into that pre-registration before its first trade. Direction is the reason this is conservative, not lenient: $0.40 is the *cheaper* assumption, so a FAIL at $0.40 is a safe FAIL. **Practical rule — do not break it:** no net reading is re-stated at $0.57 as if it were the bar; $0.57 appears only as a diagnostic (`equity_runway.py --cost 0.285`) and a documented sensitivity. Tool defaults are unchanged (`--cost 0.20`/side, `--spread 0.40`) so no pasted command quietly changes. Evidence: `docs/ANALYSIS-2026-11-22-a6-all-in-cost-model.md`, `docs/REVIEW-2026-11-22-a6-cost-decision.md`. The decisive line is unchanged: **the book is negative at $0.00** (−0.085R book, −0.035R era; breakeven decisive W/R 40.0% vs 33.2%), so no cost assumption makes it pay.

**Feed: three outages in six days — a host action, now recorded.** `python3 tools/feed_forensics.py` works minute by minute and uses the *other* feed as the witness (a fresh quote during an expected-open minute with no bar proves the broker was ticking; `STALE` logger rows prove nothing). Result: **11-04 08:17→19:33 (676 open min)**, **11-05 03:00→03:26 (26 min, #819 open)** and **11-06 13:50→20:55 (425 min)** were `BOTH FEEDS DOWN`, plus the two known Sunday-reopen `PRICE-FEED ONLY` holes (10-19, 10-25). No position was open on 11-04 or 11-06. **#819 is not judgeable on bar data** — its 26-minute hole overlaps a ratcheted-stop position, so the BE path is unobserved for it even though the P&L is a scratch either way. **This supersedes the 11-12 note** that read the 11-06 flag off the logger's row count and concluded "no host action is implied". Evidence: `docs/ANALYSIS-2026-11-22-feed-holes-november.md`.

**Cost and clock:** quote coverage **37/14 complete UTC days and 4/2 weekends** (111,607 rows) — the sample target is long met. Spread-only measured round trip **$0.55** median, p90 $0.57, max $2.61 (weekly open); matched-trade mean/median **$0.55** on 420 trades. Broker offset **+2h**, EU rule fits 100.00% of 75,495 rows. Spec re-captured `2026-11-22 07:56:16 UTC`: **REAL**, 1:1000, build 6230, **IOC only**, contract 100. **New spec drift, recorded not acted on:** `volume_min` moved **0.01 → 0.001** at `2026-11-20 13:56`; `LOT_SIZE` is 0.01 so no behaviour changed, and B4's sizing check reads the spec at run time rather than a constant.

**Engine + readiness:** `live_readiness.py` = **17 PASS / 0 TODO / 3 MANUAL; LIVE GATE CLOSED**. **Every code check is PASS**; the three MANUAL items are the cost model (A6 — analysis *and* owner decision done; promotion still needs demo fills or a broker statement), DEMO-account evidence (B5, host/operator — the file does not exist) and independent edge evidence (Track A). `readiness.py` gained a **`cost_basis`** row and a **Rule** blocker ("no new reading at the measured cost until 2026-12-01"), and the dashboard header labels $0.40 as *binding now* with $0.57 and its start date beside it, so the two numbers cannot be confused. Tests: `test_cost_model.py` **19**, `test_feed_forensics.py` **13**, `test_live_readiness.py` **25**, `test_readiness_tab.py` **16**, `test_live_manage.py` **25**, `test_live_safety.py` **28**, `test_manual_chart.py` **32**, `goldbot/tests` **64**. No `engine.py` / `trade_filter.py` / paper-path file was modified this session, so smoke was not re-run. A green scorecard is a code check and **never** permission for G2.

**Next queue:** **B5** is the lowest-numbered open Track-B step and it is a **host/operator action** (DEMO-account evidence written to `docs/` as **DEMO-EVIDENCE.md** — a file to be created, including a 48 h stable run). It has a **precondition**: a 48 h run needs a feed that survives 48 h, so restart durability comes first and `python3 tools/feed_forensics.py` is the acceptance test. **A2** independently awaits a verified flat-host window. **A6 is no longer waiting on anyone** — the owner decided on 2026-11-22; the next cost action is writing `$0.57` into the *next* window's pre-registration, which cannot happen before 2026-12-01. Remain paper-only. For the complete queue and ritual, follow `docs/EXECUTION-PLAN.md`.

## 2026-11-22 (later) — §1 superseded (A6 cost decision recorded; collection 564 unchanged)

*(The block below was the 2026-11-22 §1 state as written after the A6 analysis and before the A6 cost
decision was recorded the same day. Preserved verbatim; only its heading level was demoted. Nothing in it
is current — `$0.40` is still the binding cost, but the owner-decision sentence it leaves open has since
been answered (`docs/REVIEW-2026-11-22-a6-cost-decision.md`). Numbers are unchanged: nothing traded.)*

#### 1. Where things stand (as of **2026-11-22 — collection 564; log through 2026-11-20 21:57 UTC; A6 analysis complete; no open paper trade**)

**Stance:** paper-only. `TRADING_MODE = "FORWARD_TEST"`; no real order was placed and the LIVE gate is still **CLOSED**. Stop geometry remains **`SL_CLEAR_ATR = 0.5`**; the owner-signed `structstop1.5` pre-registration is still **not deployed**. `RR_TARGET = 1.5`, `BE_TRIGGER_R = 0.75`, `MAX_HOLD_MINUTES = 240`, the 30-min entries-only gap guard and the B2/B3 broker-side management/reconciliation are unchanged. **No strategy variable changed.** The registered **$0.40 cost assumption did not change either** — the measured $0.57 is now documented as the alternative and left to the owner (§ "Cost and clock" below).

**The book:** **998 closed** (219W/440L/336BE/3TIME; **33.2% decisive [29.7–36.9]**), engine ledger **$90.55**, true equity **$73.61**, net **−$825.59** at the registered $0.40 round trip and **−$993.90** at the measured all-in $0.57. Log 76,725 bars through `2026-11-20 21:57:03 UTC`; no open trade (`next_trade_num: 999`). `check_data.py`: **0 fail / 9 documented warnings**; the machine snapshot in this file is **FRESH** after the `--update` this session. The paper ledger remains an unedited counter; the signed policy remains **"no rebaseline ever — let it go negative."**

**Open experiment (observation only):** structural-stop era **n=501** (134W/229L/136BE/2TIME), decisive **36.9% [32.1–42.0]**, gross **−0.035R/trade**, SL/day **6.03**, SL share **45.7%**, scratch **27.1%**, average SL **$6.07**, era DD **$207.87**. Geometry guard **PASS**: 0 stops inside level, 81.4% level-bound, +0.50 ATR median clearance, 3.14 ATR median risk. The bar card reads B1/B2/B3/C1/C2/A4/A5 **OK** and both revert triggers (R4 ≤ −0.20R, R5 > 2.2× avg SL) are **clear**. The 10-19 judgement is closed; its lapsed n=150 arm is not reopened by later data. **No demonstrated edge after costs.**

**Gap rides:** registered count **7** (threshold 2), 1 reopen gapped through the stop, **0** exits worse than the stop, 3 scratch stops, **0** weekend rides — recorded, not re-judged; the §7 judgement stays closed. The broker's daily break remains the observed **`21:58→23:00` UTC** schedule adopted **2026-11-02** (offset unchanged at `+7200 s`), and `derive_daily_closure()` follows it from the price log on its own.

**A6 DONE 2026-11-22 (analysis only) — the all-in cost model exists.** `python3 tools/cost_model.py` models the four legs and labels each one: **spread $0.55 OBSERVED** (median over 420 trades joined to a fresh quote at entry *and* exit), **swap −$2.66 COMPUTED** (spec points × $0.01/point at 0.01 lot, triple-WED, rollover instant derived from the confirmed EU DST rule — and it is **both-sided**, longs pay −69.5 pts while shorts earn +15.07), **slippage $0.02 and commission $0.00 ASSUMED** and declared **unobservable from a quotes CSV** with sensitivity ranges (0/0.01/0.02 per side; 0/0.05/0.10 per round trip). All-in **≈$0.57**, which is **9.7% p50 / 17.0% p90** of each trade's own 1R — the live 20%-of-1R veto blocks 5.0% of measured flow. **The decisive line: the book is negative at $0.00** (−0.085R whole book, −0.035R era, breakeven decisive W/R 40.0% vs 33.2%), so no cost assumption can make it pay and none was adopted. Evidence: `docs/ANALYSIS-2026-11-22-a6-all-in-cost-model.md`.

**Feed: three outages in six days — a host action, now recorded.** New `python3 tools/feed_forensics.py` works minute by minute and uses the *other* feed as the witness (a fresh quote during an expected-open minute with no bar proves the broker was ticking; `STALE` logger rows prove nothing). Result: **11-04 08:17→19:33 (676 open min)**, **11-05 03:00→03:26 (26 min, #819 open)** and **11-06 13:50→20:55 (425 min)** were `BOTH FEEDS DOWN`, plus the two known Sunday-reopen `PRICE-FEED ONLY` holes (10-19, 10-25). No position was open on 11-04 or 11-06. **#819 is not judgeable on bar data** — its 26-minute hole overlaps a ratcheted-stop position, so the BE path is unobserved for it even though the P&L is a scratch either way. **This supersedes the 11-12 note** that read the 11-06 flag off the logger's row count and concluded "no host action is implied". Evidence: `docs/ANALYSIS-2026-11-22-feed-holes-november.md`.

**Cost and clock:** quote coverage **37/14 complete UTC days and 4/2 weekends** (111,607 rows) — the sample target is long met. Spread-only measured round trip **$0.55** median, p90 $0.57, max $2.61 (weekly open); matched-trade mean/median **$0.55** on 420 trades. Broker offset **+2h**, EU rule fits 100.00% of 75,495 rows. Spec re-captured `2026-11-22 07:56:16 UTC`: **REAL**, 1:1000, build 6230, **IOC only**, contract 100. **New spec drift, recorded not acted on:** `volume_min` moved **0.01 → 0.001** at `2026-11-20 13:56`; `LOT_SIZE` is 0.01 so no behaviour changed, and B4's sizing check reads the spec at run time rather than a constant.

**Engine + readiness:** `live_readiness.py` = **17 PASS / 0 TODO / 3 MANUAL; LIVE GATE CLOSED**. **Every code check is PASS**; the three MANUAL items are the cost model (A6 — analysis done, promotion needs demo fills or a broker statement), DEMO-account evidence (B5, host/operator — the file does not exist) and independent edge evidence (Track A). `tools/test_cost_model.py` **19**, `tools/test_feed_forensics.py` **13**, `test_live_readiness.py` **25**, `test_readiness_tab.py` **16**, `test_live_manage.py` **25**, `test_live_safety.py` **28**, `test_manual_chart.py` **32**, `goldbot/tests` **64**. No `engine.py` / `trade_filter.py` / paper-path file was modified this session, so smoke was not re-run. A green scorecard is a code check and **never** permission for G2.

**Next queue:** **B5** is the lowest-numbered open Track-B step and it is a **host/operator action** (DEMO-account evidence written to `docs/` as **DEMO-EVIDENCE.md** — a file to be created, including a 48 h stable run). It now has a **precondition**: a 48 h run needs a feed that survives 48 h, so restart durability comes first and `python3 tools/feed_forensics.py` is the acceptance test. **A2** independently awaits a verified flat-host window. **A6's owner decision** (adopt $0.57 as the yardstick, or keep $0.40 and pre-register $0.57 for the next window) is the only other thing waiting on the owner. Remain paper-only. For the complete queue and ritual, follow `docs/EXECUTION-PLAN.md`.

## 2026-11-22 — §1 superseded (A6 analysis complete; collection 564)

*(The following is the 2026-11-12 current-state block, preserved verbatim when §1 was refreshed on 2026-11-22.
Only its heading level was demoted so this file's `## ` blocks stay flat.)*

#### 1. Where things stand (as of **2026-11-12 — collection 480; log through 2026-11-11 23:59 UTC; B4 complete; no open paper trade**)

**Stance:** paper-only. `TRADING_MODE = "FORWARD_TEST"`; no real order was placed and the LIVE gate is still **CLOSED**. Stop geometry remains **`SL_CLEAR_ATR = 0.5`**; the owner-signed `structstop1.5` pre-registration is still **not deployed**. `RR_TARGET = 1.5`, `BE_TRIGGER_R = 0.75`, `MAX_HOLD_MINUTES = 240`, the 30-min entries-only gap guard and the B2/B3 broker-side management/reconciliation are unchanged. **No strategy variable and no cost assumption changed.** B4 (2026-11-12) touched the LIVE order path only.

**The book:** **887 closed** (191W/388L/305BE/3TIME; **33.0% decisive [29.3–36.9]**), engine ledger **$130.70**, true equity **$113.76**, net **−$741.04** at the registered $0.40 round trip. Log 67,149 bars through `2026-11-11 23:59:05 UTC`; no open trade (`next_trade_num: 888`). `check_data.py`: **0 fail / 9 documented warnings**; the machine snapshot in this file is **FRESH**. The paper ledger remains an unedited counter; the signed policy remains **"no rebaseline ever — let it go negative."**

**Open experiment (observation only):** structural-stop era **n=390** (106W/177L/105BE/2TIME), decisive **37.5% [32.0–43.2]**, gross **−0.028R/trade** on the pressure-report scale, SL/day **5.90**, SL share **45.4%**, scratch **26.9%**, average SL **$6.01**, era DD **$200.06**. Geometry guard **PASS**: 0 stops inside level, 83.8% level-bound, +0.50 ATR median clearance, 3.3 ATR median risk. The bar card reads B1/B2/B3/C1/C2/A4/A5 **OK**. The 10-19 judgement is closed; its lapsed n=150 arm is not reopened by later data. **No demonstrated edge after costs.**

**Gap rides:** registered count **6** (threshold 2), 1 reopen gapped through the stop, **0** exits worse than the stop, 3 scratch stops, **0** weekend rides — recorded, not re-judged; the §7 judgement stays closed. **New observation (no action):** the broker moved its daily break from `20:58→22:00` to `21:58→23:00` UTC starting **2026-11-02** with **no** offset change (still `+7200 s`), i.e. a schedule change, not DST. `derive_daily_closure()` now derives exactly `((21,58),(23,0))` from the price log, so the deployed guard follows it on its own.

**G1 / A2:** G1 remains signed for the single registered change `SL_CLEAR_ATR 0.5 → 1.5`. A2 is still blocked on an actual **flat-host check at deploy time** — the local book is flat, but this checkout cannot reach the production host, so that is not host evidence. The cutover remains the host's `autosync: merge upstream` commit time, not this session's date or merge time.

**Track B — B4 DONE 2026-11-12:** the LIVE order path now refuses to send without (1) `terminal_info().connected` **and** `trade_allowed`, (2) a lot size on the **broker's own** `volume_min`/`volume_step`/**`volume_max`** grid with SL/TP outside its `trade_stops_level`, and (3) a **measured** round trip ≤ `LIVE_COST_MAX_PCT_OF_R = 20%` of 1R. Free margin is checked through the broker's `order_calc_margin()` (leverage-aware — the captured spec is 1:1000). Every refusal happens before `order_send` and alerts once. Scorecard **14→17 PASS, 3→0 TODO, 3 MANUAL**, gate **CLOSED**; 28 new hermetic tests, smoke **Scenario AD**, and each check re-pinned through the call graph so a disconnected guard goes red again. **No broker connection, no arming, no order, no strategy change.** Evidence: `docs/ANALYSIS-2026-11-12-b4-live-order-safety.md`.

**Cost and clock:** quote coverage **27/14 complete UTC days and 3/2 weekends**; spread-only measured round trip on **309** matched trades mean/median **$0.55**, p90 $0.57 (max $1.66). This is **not** the all-in model — slippage/commission/swap remain unresolved, so the registered **$0.40 stays fixed** pending A6. The 2026-11-06 "logger STALE" flag does **not** recur: quotes are continuous to `2026-11-11 23:59:30` and the price log to `23:59:05`, both alive at the collection boundary. Broker offset **+2h**, EU rule fits 100% of 56,304 rows. Captured symbol spec remains **REAL / IOC-only**; any DEMO evidence must use a DEMO account and a separate data directory.

**Engine + readiness:** `live_readiness.py` = **17 PASS / 0 TODO / 3 MANUAL; LIVE GATE CLOSED**. **Every code check is now PASS**; the three MANUAL items are the complete cost model (A6), DEMO-account evidence (B5, host/operator — the file does not exist yet) and independent edge evidence (Track A). `smoke_test.py` A–AD PASSED; `test_live_manage.py` **25**, `test_live_readiness.py` **24**, `test_live_safety.py` **28**, `test_readiness_tab.py` **16**, `test_manual_chart.py` **32**, `goldbot/tests` **64**. `py_compile` OK. An AST diff against the previous commit shows **`execute_live_trade` is the only changed function** — the paper path is byte-identical. A green scorecard is a code check and **never** permission for G2.

**Next queue:** **B5** is now the lowest-numbered open Track-B step and it is a **host/operator action** (DEMO-account evidence written to `docs/` as `DEMO-EVIDENCE.md`, including a 48 h stable run — DEMO account, separate data dir). **A2** independently awaits a verified flat-host window. **A6** (complete cost model) follows the preceding Track-B queue step and its sample gate is already met. Remain paper-only. For the complete queue and ritual, follow `docs/EXECUTION-PLAN.md`.


---

## 2026-11-12 — §1 superseded (B4 complete; collection 480)

*(The following is the 2026-11-06 current-state block, preserved verbatim when §1 was refreshed on 2026-11-12.
Only its heading level was demoted so this file's `## ` blocks stay flat.)*

#### 1. Where things stand (as of **2026-11-06 — collection 435; log through 08:59 UTC; B3 complete; no open paper trade**)

**Stance:** paper-only. `TRADING_MODE = "FORWARD_TEST"`; no real order was placed and the LIVE gate is still CLOSED. Stop geometry remains **`SL_CLEAR_ATR = 0.5`**; the owner-signed `structstop1.5` pre-registration has not been deployed. `RR_TARGET = 1.5`, `BE_TRIGGER_R = 0.75`, `MAX_HOLD_MINUTES = 240`, the 30-min entries-only gap guard, B2 broker-side management, and B3 reconciliation are unchanged. No strategy variable or cost assumption changed.

**The book:** **840 closed** (175W/370L/292BE/3TIME; **32.1% decisive [28.3–36.1]**), engine ledger **$73.70**, true equity **$56.75**, net **−$779.25** at the registered $0.40 round trip. Log 62,670 bars through `2026-11-06 08:59:02 UTC`; no open trade (`next_trade_num: 841`). `check_data.py`: **0 fail / 9 documented warnings**; the refreshed machine snapshot in this file is FRESH. The paper ledger remains an unedited counter; the signed policy remains **“no rebaseline ever — let it go negative.”** Runway read: approximately **71 closed trades / 5.4 trading days** to zero at the current point estimate (90% bootstrap 60–834; 10% draws show no burn); `tools/equity_runway.py` is read-only.

**Open experiment (observation only):** structural-stop era **n=343** (90W/159L/92BE/2TIME), decisive **36.1% [30.4–42.3]**, gross **−0.060R/trade** on the pressure-report scale, SL/day **6.12**, SL share **46.36%**, scratch **26.82%**, average SL **$6.01**, era DD **$200.06**. Geometry guard **PASS**: 0 stops inside level, 82.5% level-bound, +0.50 ATR median clearance, 3.27 ATR median risk. The 10-19 judgement is closed; its lapsed n=150 arm is not reopened by later data. **No demonstrated edge after costs.** Gap report now counts 5 scheduled-closure rides (threshold 2), with 1 reopen through the stop, 0 exits worse than stop, and 0 weekend rides; this is a fresh observation, not a re-judgement or permission to alter the frozen gap guard.

**G1 / A2:** G1 remains signed for the single registered change `SL_CLEAR_ATR 0.5 → 1.5`. A2 is still blocked on an actual **flat-host check at deploy time**. The local book is flat, but this checkout cannot reach or verify the production host, so do not treat that as host evidence. The eventual cutover remains the host's `autosync: merge upstream` commit time, not this session's date or merge time.

**Track B — B3 DONE 2026-11-06:** LIVE startup and every possible order now reconcile positions by symbol + magic; one valid orphan can be adopted, its ticket↔trade-number mapping is persisted, and broker deal history books actual profit/commission/swap/fee idempotently. Ambiguous/multiple positions, query failures, unknown exit reasons, or missing deal evidence remain fail-closed and block new exposure; no estimated P&L is invented. Fake-MT5 restart tests and reachable-call-graph checks pass. This is code evidence only—not broker/DEMO evidence. **B4 is next**: connection, sizing/stops, and spread-as-%-of-risk guards.

**Cost and clock:** quote coverage meets **21/14 complete UTC days and 2/2 weekends**. Spread-only measured round trip on 262 matched trades: mean/median **$0.55**, p90 **$0.57**. This is not the all-in model (slippage, commission, and swap remain unresolved); the registered $0.40 assumption stays fixed pending A6. The final digest flagged `mt5quotes-gold` **STALE** (newest row ≈0.6 h old while market-open); host-side feed health must be verified before relying on continued coverage. The broker offset is +2h since 2026-10-25 22:00:30 UTC; EU DST rule fits 100% of observed rows. Captured symbol spec remains **REAL / IOC-only**; any future DEMO evidence must use a DEMO account and separate data directory.

**Engine + readiness:** `live_readiness.py` = **14 PASS / 3 TODO / 3 MANUAL; LIVE GATE CLOSED**. B3 moved `position_reconcile` and `deal_reconcile` to PASS. Remaining code TODOs are B4 (`disconnect_safety`, `sizing_limits`, `cost_guard`); MANUAL items are complete-cost, DEMO evidence, and independent-edge evidence. `smoke_test.py` A–AC PASSED; `test_live_manage.py` **25**, `test_live_readiness.py` **22**, and `goldbot/tests` **64** passed. No host access, broker connection, arming, or order occurred.

**Next queue:** the final ritual digest reports `mt5quotes-gold` stale; under `docs/EXECUTION-PLAN.md` §6, first verify/recover this host-side feed (not reachable from the checkout). Once feed health is confirmed, B4 is the next repo-code step. A2 independently awaits a verified flat-host window; A6's quote sample gate is met but follows the preceding Track-B step. Remain paper-only. For the complete queue and ritual, follow `docs/EXECUTION-PLAN.md`.

## 2026-11-06 — §1 superseded (B3 complete; collection 435)

*(The following is the 2026-10-30 current-state block, preserved verbatim when §1 was refreshed on 2026-11-06.)*

## 1. Where things stand (as of **2026-10-30 — data collection 381; bar log through 02:59 UTC; sim ledger $52.98 / true equity $36.05 with ≈38 trades of runway, no top-up — see `docs/ANALYSIS-2026-10-30-simulated-equity-and-paper-runway.md`**)

**Stance:** paper-only. `TRADING_MODE = "FORWARD_TEST"` and no real order is possible without two independent gates (`docs/EXECUTION-PLAN.md`, “What the phrase means”). Stop geometry is still **`SL_CLEAR_ATR = 0.5`** — registered on 2026-10-27, **not yet deployed**; `RR_TARGET = 1.5`, `BE_TRIGGER_R = 0.75`, `MAX_HOLD_MINUTES = 240`, the 30-min entries-only closure guard (`71317da`) and the 10-26 LIVE-path hardening are frozen — one variable per window. **B2 (2026-10-28) touched the LIVE path only:** the broker now holds the +0.75R ratchet and the 240-min time stop, so paper and LIVE are the *same* strategy; the paper engine, its ledger and every frozen constant are unchanged.

**The book:** **758 closed** (150W/334L/271BE/3TIME; **31.0%** decisive [27.0–35.2]), engine ledger **$52.98**, true equity **$36.05**, net **−$767.15** at the registered $0.40 round trip. Log 56 190 bars to `2026-10-30 02:59:04 UTC`; `check_data.py` 0 fail/8 warn; `handoff_check.py` FRESH (2 advisory); **SELL #759 open** (`next_trade_num: 760`).

**Open experiment:** struct-stop era **n=261** (65W/123L/71BE/2TIME), decisive **34.6% [28.1–41.6]**, gross **−0.098R/trade** ($−145.14; decisive-only denominator −0.136R), SL/day 6.15, SL share **47.1%**, scratch 27.2%, avg SL $5.80, era DD **$191.04**; geometry guard **PASS** (0 stops inside the level, 82.4% level-bound, +0.50 ATR clearance, 3.32 ATR median risk). The bar card reads **B1/B2/B3/A4/A5**, with **B2 a fresh FAIL** (SL share 47.13% vs the 47.0% bar) and C2 still FAIL. The **10-19 judgement is closed** (SCREEN MET at n=139, n=150 PASS arm lapsed with its time gate) — the numbers above are grown-sample observations, never a re-judgement. **No demonstrated edge after cost.**

**The paper ledger is a counter, not capital — and it is running out (2026-10-30 answer: no top-up).** Paper always trades `LOT_SIZE` (0.01): `size_lots()` returns it whenever there is no broker account, by the 10-17 correction that stopped the paper book being sized off its own balance. So the ledger number moves no entry, exit, lot, parameter, R/trade, era DD or registered bar — only `engine_ledger_usd`, i.e. a **ledger edit**, which is what `handoff_check`'s money rule calls tampering and what erased $24.74 of real losses on 2026-09-09 (the $16.93 drift still in these numbers is its signature). What is real is the **runway**: **−$0.94/closed trade** net (era, $0.40 RT) at **13.1 trades/active day** against $36.05 is **≈38 closed trades ≈ 2.9 trading days** to zero, bootstrap 90% **33–336 trades** (6% of draws have no burn at all — n=261 cannot separate the era from break-even), and there is **no balance floor** (a negative ledger is a supported, tested state). **OWNER DECISION (2026-10-30, signed): "no rebaseline ever — let it go negative."** No top-up, no reset, no edit to `trades.csv` or `status.json` — ever. The book is *expected* to cross zero and keep trading on a negative ledger (a supported, tested state), and nothing is ever rebased. The **rebaseline-at-zero proposal** that was written first (`docs/ANALYSIS-2026-10-30-simulated-equity-and-paper-runway.md` §5) is **declined, unsigned and unadopted** — it stays on the record and may never be cited as policy; the decision is §8 of the same doc. Two consequences were written down with it: a negative `equity` on the dashboard will *look* like the 2026-10-19 phantom incident and is not it (a real book loses ~$1/trade, not $4,000), and `handoff_check`'s money rule stays armed against exactly this — a ledger that moves with no trades behind it. Check the policy state, the burn and the runway with `python3 tools/equity_runway.py` (`--strict` = exit 1 at/under $0, an **alert only**; it authorises nothing).

**G1 is SIGNED (2026-10-27, branch A) — `structstop1.5` is the registered window and A2 (the deploy) is still next:** the §7 closure-gap REVERT trigger had fired (3 rides vs threshold 2, 0 gap-through, 0 worse exits, 0 weekend rides) and its literal response was a revert to `2·ATR / 3·ATR`; the owner chose the pack's option **(A)** instead — one further step, `SL_CLEAR_ATR 0.5 → 1.5`, so `docs/PREREG-2026-10-26-structstop1.5.md` is the binding bar for one window (**registered, not deployed**; its §3–§7 numbers may not be edited after outcomes are seen). The registered eligibility bar is **3/4** (trade count −21.9%), the costed replay puts `1.5` at **−0.046R/t** at $0.20/side vs live **−0.141** and the literal revert **−0.155**, and PASS needs ≈**48%** decisive WR at n=150 against a 34.6% reading — **KEEP-with-no-edge or REVERT remain the likely readings**: this is a stop-hunt defect fix, not a claim of edge. **A2's only remaining condition is a host action**: the one line must land while no position is open — **it is blocked right now by open SELL #759** (and the host deploys from its own `0 */3 * * *` cron, which this repo session cannot see or drive); the cutover is the host's `autosync: merge upstream` commit time. Decision records: `docs/REVIEW-2026-10-27-g1-decision.md`, `docs/BRIEF-2026-10-27-g1-owner-decision.md`.

**B2 DONE (2026-10-28) — the LIVE path now runs the same exits as paper:** `execute_live_trade` records the position the broker holds (ticket, sizing risk, entry/SL/TP/time, entry context) and persists it; `run_live` calls `live_manage_open_position()` every 5 s pass, which sends `TRADE_ACTION_SLTP` to move the stop **to entry** at +0.75R and a market close by ticket at 240 min, booking the exit through the **same** `_maybe_time_stop()` the paper path uses (one ledger row, one counter). Rejections are retried once only when the *market* moved (requote/price changed/off/timeout/connection), never on a logic reject; an action is booked only after `TRADE_RETCODE_DONE`; the stop can only tighten and only fires once; management still runs while the process is **disarmed** because both actions reduce risk; a position the broker closed behind the engine books **nothing** (no invented exit price — that is B3), raises one loud alert and **blocks new LIVE entries** until reconciled. Scorecard **11 PASS / 6 TODO / 3 MANUAL, gate CLOSED**; the two checks were made **call-graph** checks (a helper `run_live` cannot reach no longer passes, and no comment/docstring can satisfy a check). Evidence: `docs/DECISION-2026-10-28-b2-broker-be-and-time-stop.md`, `docs/REVIEW-2026-10-28-b2-broker-be-time-stop.md`. **What it does not prove:** no demo-account evidence (B5), no deal-level reconciliation (B3), single position only, and if the process is down when +0.75R or 240 min is crossed only the broker's own SL/TP protects the trade.

**Cost and clock:** quote logger **15/14 complete UTC days, 1/2 weekends** (measured round trip mean/median **$0.55**, p90 $0.56, max $0.68) vs the registered $0.40 — $0.40 stays registered until 14 days **and two weekends** (`tools/xm_quote_report.py`, A6). Broker offset **+2h** since `2026-10-25 22:00:30 UTC`, EU rule fits 100% of 34 343 observed rows; the first post-DST daily break `2026-10-26 20:58:09 → 22:00:04` matches `derive_daily_closure()` exactly. Spec `filling_mode = 2` = **IOC only**; account kind **REAL** (a live pilot needs a DEMO account + separate data dir).

**Engine + live gate:** the paper path is stable (`smoke_test.py` A–Z + **AA** + **AB** + **AC** PASSED, 19 `test_live_manage` tests, 20 `live_readiness` tests, 64 `goldbot` tests, 16 readiness-tab tests, 18 new `test_equity_runway` tests, `py_compile` OK). `python3 tools/live_readiness.py` = **11 PASS / 6 TODO / 3 MANUAL → LIVE GATE CLOSED**; the six TODOs are exactly Track B3 (reconciliation: 2 checks) and B4 (disconnect, sizing, cost: 3 checks) plus `quote_sample` (data, waiting on the logger), and the three MANUAL items are operator/evidence items. None of them is permission to trade.

**Pressure:** composite still collinear with side — context, never a signal or a gate. The owner's manual pressure/hold hypothesis remains unmeasured; the private observation-log template is the “Manual observation record” appendix of `docs/EXECUTION-PLAN.md`.

**One-line prompt:** **“Follow execution plan.”** — `docs/EXECUTION-PLAN.md` (“What the phrase means”) states exactly what it authorizes and the two approval gates.

---

---

## 2026-10-30 03:00 UTC — §1 before the paper-ledger-runway answer (the 2026-10-28 / B2 block)

*(Written 10-28 and never archived then — this entry fills that gap and supersedes it. The block below
is the state the 10-30 session inherited.)*

## 1. Where things stand (as of **2026-10-28 — data collection 370; bar log through 17:59 UTC; B2 DONE in Track B, A2 (`structstop1.5` deploy) still the next Track-A step**)

**Stance:** paper-only. `TRADING_MODE = "FORWARD_TEST"` and no real order is possible without two independent gates (`docs/EXECUTION-PLAN.md`, “What the phrase means”). Stop geometry is still **`SL_CLEAR_ATR = 0.5`** — registered on 2026-10-27, **not yet deployed**; `RR_TARGET = 1.5`, `BE_TRIGGER_R = 0.75`, `MAX_HOLD_MINUTES = 240`, the 30-min entries-only closure guard (`71317da`) and the 10-26 LIVE-path hardening are frozen — one variable per window. **B2 (2026-10-28) touched the LIVE path only:** the broker now holds the +0.75R ratchet and the 240-min time stop, so paper and LIVE are the *same* strategy; the paper engine, its ledger and every frozen constant are unchanged.

**The book:** **737 closed** (146W/322L/266BE/3TIME; **31.2%** decisive [27.2–35.5]), engine ledger **$89.04**, true equity **$72.11**, net **−$722.69** at the registered $0.40 round trip. Log 54 333 bars to `2026-10-28 17:59:05 UTC`; `check_data.py` 0 fail/8 warn; `handoff_check.py` FRESH (2 advisory); no open trade (`next_trade_num: 738`).

**Open experiment:** struct-stop era **n=240** (61W/111L/66BE/2TIME), decisive **35.5% [28.7–42.9]**, gross **−0.078R/trade** ($−109.08; decisive-only denominator −0.113R), SL/day 6.17, SL share 46.2%, scratch 27.5%, avg SL $5.73, era DD $154.98; geometry guard **PASS** (0 stops inside the level, 82.5% level-bound, +0.50 ATR clearance, 3.33 ATR median risk). The bar card reads **B1/B2/B3/A4/A5 OK, C1 OK, C2 FAIL** (decisive WR 35.47% vs the 36.0% baseline). The **10-19 judgement is closed** (SCREEN MET at n=139, n=150 PASS arm lapsed with its time gate) — the numbers above are grown-sample observations, never a re-judgement. **No demonstrated edge after cost.**

**G1 is SIGNED (2026-10-27, branch A) — `structstop1.5` is the registered window and A2 (the deploy) is still next:** the §7 closure-gap REVERT trigger had fired (3 rides vs threshold 2, 0 gap-through, 0 worse exits, 0 weekend rides) and its literal response was a revert to `2·ATR / 3·ATR`; the owner chose the pack's option **(A)** instead — one further step, `SL_CLEAR_ATR 0.5 → 1.5`, so `docs/PREREG-2026-10-26-structstop1.5.md` is the binding bar for one window (**registered, not deployed**; its §3–§7 numbers may not be edited after outcomes are seen). The registered eligibility bar is **3/4** (trade count −21.6%), the costed replay puts `1.5` at **−0.046R/t** at $0.20/side vs live **−0.141** and the literal revert **−0.155**, and PASS needs ≈**48%** decisive WR at n=150 against a 35.8% reading — **KEEP-with-no-edge or REVERT remain the likely readings**: this is a stop-hunt defect fix, not a claim of edge. **A2's only remaining condition is a host action**: the one line must land while no position is open (true at the 18:54:49 UTC snapshot, but the host deploys from its own `0 */3 * * *` cron, which this repo session cannot see or drive), and the cutover is the host's `autosync: merge upstream` commit time. Decision records: `docs/REVIEW-2026-10-27-g1-decision.md`, `docs/BRIEF-2026-10-27-g1-owner-decision.md`.

**B2 DONE (2026-10-28) — the LIVE path now runs the same exits as paper:** `execute_live_trade` records the position the broker holds (ticket, sizing risk, entry/SL/TP/time, entry context) and persists it; `run_live` calls `live_manage_open_position()` every 5 s pass, which sends `TRADE_ACTION_SLTP` to move the stop **to entry** at +0.75R and a market close by ticket at 240 min, booking the exit through the **same** `_maybe_time_stop()` the paper path uses (one ledger row, one counter). Rejections are retried once only when the *market* moved (requote/price changed/off/timeout/connection), never on a logic reject; an action is booked only after `TRADE_RETCODE_DONE`; the stop can only tighten and only fires once; management still runs while the process is **disarmed** because both actions reduce risk; a position the broker closed behind the engine books **nothing** (no invented exit price — that is B3), raises one loud alert and **blocks new LIVE entries** until reconciled. Scorecard **11 PASS / 6 TODO / 3 MANUAL, gate CLOSED**; the two checks were made **call-graph** checks (a helper `run_live` cannot reach no longer passes, and no comment/docstring can satisfy a check). Evidence: `docs/DECISION-2026-10-28-b2-broker-be-and-time-stop.md`, `docs/REVIEW-2026-10-28-b2-broker-be-time-stop.md`. **What it does not prove:** no demo-account evidence (B5), no deal-level reconciliation (B3), single position only, and if the process is down when +0.75R or 240 min is crossed only the broker's own SL/TP protects the trade.

**Cost and clock:** quote logger **13/14 complete UTC days, 1/2 weekends** (159 matched trades, measured round trip mean/median **$0.55**, p90 $0.56, max $0.68) vs the registered $0.40 — $0.40 stays registered until 14 days + 2 weekends (`tools/xm_quote_report.py`, A6). Broker offset **+2h** since `2026-10-25 22:00:30 UTC`, EU rule fits 100% of 30 621 rows; the first post-DST daily break `2026-10-26 20:58:09 → 22:00:04` matches `derive_daily_closure()` exactly. Spec `filling_mode = 2` = **IOC only**; account kind **REAL** (a live pilot needs a DEMO account + separate data dir).

**Engine + live gate:** the paper path is stable (`smoke_test.py` A–Z + **AA** + **AB** + **AC** PASSED, **19** new `tools/test_live_manage.py` tests, **20** `live_readiness` tests, 64 `goldbot` tests, 16 readiness-tab tests, `py_compile` OK). `python3 tools/live_readiness.py` = **11 PASS / 6 TODO / 3 MANUAL → LIVE GATE CLOSED**; the six TODOs are exactly Track B3 (reconciliation: 2 checks) and B4 (disconnect, sizing, cost: 3 checks) plus `quote_sample` (data, waiting on the logger), and the three MANUAL items are operator/evidence items. None of them is permission to trade.

**Pressure:** composite still collinear with side (BUY 95 aligned / 6 mixed, SELL 134 / 5 on the current era) — context, never a signal or a gate. The owner's manual pressure/hold hypothesis remains unmeasured; the private observation-log template is the “Manual observation record” appendix of `docs/EXECUTION-PLAN.md`.

**One-line prompt:** **“Follow execution plan.”** — `docs/EXECUTION-PLAN.md` (“What the phrase means”) states exactly what it authorizes and the two approval gates.

---

## 2026-10-27 12:00 UTC — §1 before the G1 decision pack / collection-359 refresh

**This is the complete HANDOFF §1 block as it stood for collection 349 (709 closed trades, structural-stop era n=212, post-DST offset confirmed, `structstop1.5` drafted but unsigned). Nothing below is current.**

### Replaced §1 block

## 1. Where things stand (as of **2026-10-26 — data collection 349; bar log through 11:59 UTC; full audit `docs/REVIEW-2026-10-26-full-system-audit.md`**)

**Stance:** paper-only. `TRADING_MODE = "FORWARD_TEST"` and no real order is possible without two independent gates (`docs/EXECUTION-PLAN.md`, “What the phrase means”). The **DST gate is MET** — the broker offset moved `+3h → +2h` at `2026-10-25 22:00:30 UTC` (EU rule fits 100% of 24 379 observed rows). The 30-min **entries-only** daily-closure gap guard and the `#697` numbering fix are deployed (`71317da`, 10-25 02:48:12 UTC). Stop geometry is still **`SL_CLEAR_ATR = 0.5`**; `RR_TARGET = 1.5`, `BE_TRIGGER_R = 0.75`, `MAX_HOLD_MINUTES = 240` are frozen — one variable per window.

**The book:** **709 closed** (142W/306L/258BE/3TIME; 31.7% decisive), engine ledger **$131.30**, true equity **$114.34**, net **−$669.26** at the registered $0.40 round trip. No open trade (`next_trade_num: 710`). Log 51 215 bars to `2026-10-26 11:59:07 UTC`; `check_data.py` 0 fail/8 warn; `handoff_check.py` FRESH.

**Open experiment:** struct-stop era **n=212** (57W/95L/58BE/2TIME), decisive **37.5% [30.2–45.4]**, gross **−0.054R/trade**, SCREEN MET on all five checks; geometry guard **PASS** (0 stops inside level, 83.0% level-bound, +0.50 ATR clearance, 3.32 ATR median risk). The **n=150 PASS arm lapsed at the 10-19 time gate** — grown-sample readings are observations, not a re-judgement. **No demonstrated edge after cost.**

**Fired trigger + the decision now in front of the owner:** the §7 closure-gap REVERT trigger fired **3/2** (#595/#610/#687; no gap-through, no worse exit, no weekend ride). With the guard deployed and DST verified, the owner's 10-25 choice is live: **(A)** pre-register `structstop1.5` (`SL_CLEAR_ATR = 1.5`) — refreshed replay **−0.024R/t** at $0.20/side and **−0.047R** at $0.275/side vs live **−0.110 / −0.140**, passing 3 of 4 pre-declared bar points — or **(B)** the literal §7 revert to `2·ATR / 3·ATR` (worst cell at every cost, ~66% of stops back inside the level). Draft: `docs/PREREG-2026-10-26-structstop1.5.md` — **NOT registered; G1 owner sign-off required** because it supersedes the literal revert. **No parameter was changed on 10-26.**

**Cost and clock:** quote logger healthy again — **11/14 complete UTC days, 1/2 weekends**, 35 571 rows, median spread **$0.55** (measured round trip $0.55 on 131 matched trades) vs the registered $0.40. Keep $0.40 until the 14-day/two-weekend target. Spec `filling_mode = 2` = **IOC only**; account kind **REAL** (any live pilot needs a DEMO account + separate data dir). **Host action:** the quote sidecar was fresh from Sunday 22:00 UTC but the **price-bar log resumes only at 23:59:24 UTC** (~2 h of open-market M1 bars missing at the reopen) — verify `mt5feed` / the `goldbot` restart. `derive_daily_closure()` still returns `(20:58, 22:00)` because no post-DST **daily** break is logged yet; verify after tonight's break.

**Engine + live gate:** the paper path is stable (`smoke_test.py` A–Z + **AA** PASSED, 64 `goldbot` tests, 18 `live_readiness` tests, `py_compile` OK). 10-26 **LIVE-only** hardening shipped: `live_armed()` + `LIVE_HALT` kill switch, IOC filling resolved from the symbol spec, closed-bar/dedup `run_live` with its own `live_last_candle_ts` watermark. **Zero paper behaviour change.** `python3 tools/live_readiness.py` = **9 PASS / 8 TODO / 3 MANUAL → LIVE GATE CLOSED**. Track B of the execution plan closes those gaps one check at a time; Track C (go/no-go) needs both tracks plus G2.

**Pressure:** composite still collinear with side (BUY 81 aligned / 6 mixed, SELL 120 / 5) — context, never a signal. The owner's manual pressure/hold hypothesis remains unmeasured; the private observation log template is the “Manual observation record” appendix of `docs/EXECUTION-PLAN.md`.

**One-line prompt:** **“Follow execution plan.”** — `docs/EXECUTION-PLAN.md` (“What the phrase means”) states exactly what it authorizes and the two approval gates.


## 2026-10-26 14:15 UTC — §1 before the full-system audit / LIVE-gate rewrite

**This is the complete HANDOFF §1 block as it stood for collection 335 (697 closed trades, structural-stop era n=200, PR #58 deployed, pre-DST offset verification). Nothing below is current.**

### Replaced §1 block

## 1. Where things stand (as of **2026-10-25 — data collection 335; PR #58 deployed 02:48:12 UTC (`71317da`); bar log through 2026-10-23 20:57 UTC**)

**Current stance (reconciled 2026-10-25 ~03:00 UTC after PR #58 merge + autosync `71317da`; judgement recorded 2026-10-19 21:19 UTC):** paper-only; `engine.py` remains `TRADING_MODE = "FORWARD_TEST"`. PR #58 (`d38117a`: `#697` duplicate-number fix `8d84dcf` + 30-min entries-only daily-closure gap guard `4d911fa`) was merged and **deployed onto `/opt/gold` at 2026-10-25 02:48:12 UTC** (`71317da`) into the **closed weekend market** (smoke gate passed on host; zero trades active or opened since). On this session branch (`arena/c5824a9f-gold-trading-bot`), `derive_daily_closure()` gained a **DST-responsiveness refinement (`1c02b2c`)** so a Sunday `±1 h` DST transition adapts on Day 1 from the weekend reopen / post-weekend break rather than lagging ~10 trading days behind a 30-day mode, while stop/TP geometry (`SL_CLEAR_ATR = 0.5`, `RR_TARGET = 1.5`) is **held unchanged** per owner decision until the post-DST broker offset (`+2h` EU vs `+3h` US) is observed tonight/Monday.

**The book:** **697 closed trades** (140W/301L/253BE/3TIME; 31.7% decisive [27.6–36.2]), engine ledger **$136.66**, true equity **$119.70**, net **−$659.10** at the assumed $0.40 round trip (−0.214R/trade on the report's mean-1R scale). **No paper trade is open** (`status.json` `next_trade_num: 698`); the last closed bar is Friday `2026-10-23 20:57:08 UTC` ($3 996.21, ATR $1.24, RSI 71.4). Quote logging (`data collection 335`, `7b2e2ea`) has **10/14 complete UTC days, 1/2 weekends**, median $0.55 (31 653 rows), **currently STALE**: the newest synced row is **`2026-10-24 15:34:30 UTC`** (~11.3 h before the `02:48 UTC` autosync, with no `quotes-2026-10-25.csv`), meaning `mt5quotes-gold` (or the Wine MT5 terminal) stopped writing on Saturday afternoon. **Host action before Sunday reopen:** restart/verify `mt5quotes-gold` and `mt5feed` so weekend #2 and the first post-DST tick offset are captured. The $0.40 model stays registered until the 14-day/two-weekend target is met (`win_rate_report.py --spread`).

**The structural-stop evaluation was judged at its registered time gate (2026-10-19 21:00 UTC).** That judgement used the latest then-available snapshot, **n=139**; the n=150 arm was never reached, and under the registered "whichever comes first" wording the arm **lapsed with the gate** — later era growth is an observation, not a re-opened PASS/SCREEN judgement (`docs/REVIEW-2026-10-20-post-gate-refresh.md`). The era has since grown to **n=200** (55W/90L/53BE/2TIME) on the post-gate rows. The mechanical guard still **PASSES**: 0 post-cutover stops inside the tested level, 83.5% level-bound, median risk 3.33 ATR, median clearance +0.50 ATR.

Readings on n=200 (observation only — the recorded decision is the n=139 one): SL/day **6.00**, SL share **45.00%** (≤47.0%), scratch share **26.50%**, gross R/trade **−0.052R**, decisive WR **37.93% [30.4–46.0]**. Gross era P&L **−$61.49** (net **−$141.49** at $0.40), drawdown $117.02. The recorded judgement still stands: **SCREEN MET, PASS NOT MET** on the sample the bar was judged on, and **no demonstrated edge**. Do not quote the grown-sample numbers as a verdict.

**The separate §7 closure-gap REVERT trigger FIRED at 3/2 — and its required gap guard is now DEPLOYED (`71317da`).** Counting a post-cutover trade open across a >5-minute log hole classified as a scheduled daily/weekly closure gives **3** (#595, #610, #687) vs threshold 2 (`docs/REVIEW-2026-10-19-struct-stop-judgement.md` §3; `tools/check_gap_rides.py`). None of the three reopened through its stop or exited worse; one stop was ratcheted to entry, no weekend closure was ridden, and tightest reopen headroom was #610 at +$4.15. Note also that **0 of 200** post-cutover entries fell inside `[20:28, 22:00)`, whereas all 3 pre-cutover closure rides (#95, #409, #476) entered at `20:56–20:58 UTC`.

**Gap guard + next stop-geometry step (owner-decided 2026-10-25):**
- **Deployed (`71317da`, 2026-10-25 02:48:12 UTC):** `docs/PREREG-2026-10-25-gap-guard-daily-closure.md` — `GUARD_CUTOFF_MIN = 30`, **entries only** (no flattening), schedule derived from observed price-log daily breaks (`20:58 → 22:00 UTC` under `+3h`), fail-open below 3 breaks, wired ahead of trade-number assignment in both execute paths (Scenario Z).
- **DST refinement on this branch (`1c02b2c`):** EU summer time ended `2026-10-25 01:00 UTC` (US ends `2026-11-01 06:00 UTC`). A 30-day modal window (19 summer breaks) would lag ~10 trading days after a `±1 h` shift; `derive_daily_closure()` now uses a 5-break recent baseline plus immediate Day-1/Day-2 `±60 min` adaptation from the Sunday weekly reopen / post-weekend breaks (immune to feed outages; +7 hermetic checks in Scenario Z).
- **Next eligible strategy decision (after Sunday reopen / Monday confirms `+2h` vs `+3h`):** owner chose to **hold `SL_CLEAR_ATR = 0.5` + gap guard until the post-DST offset is observed**, then decide between (a) pre-registering **`structstop1.5` (`SL_CLEAR_ATR = 1.5`)** — breakeven net (`−0.000R/trade` at $0.20/side, `−0.023R` at measured $0.275/side vs live `−0.102R`/`−0.132R`, `docs/ANALYSIS-2026-10-25-stop-hunt-markouts-and-clearance-grid.md`) — or (b) executing the literal 10-05 §7 structural-stop revert (`2·ATR / 3·ATR`, worst in replay at `−0.130R`/`−0.176R`, 66.4% stops inside level). The 0.25 ATR level test remains ineligible.

**Ledger numbering fix DEPLOYED (`8d84dcf` via `71317da`):** `restore_open_trade_from_status()` now restores `next_trade_num` (`max` with CSV-derived value; smoke Scenario Y), preventing future restart-with-open-trade duplicates like `#697` (`docs/REVIEW-2026-10-25-duplicate-trade-number.md`). The historical duplicate `#697` row in `trades.csv` was deliberately left un-renumbered (row-based tools and balance chain are unaffected).

**The dashboard pressure composite remains a side proxy, not a signal.** The current re-join at n=200 is still collinear with side and has no within-side `against` bucket (BUY 76 aligned / 5 mixed; SELL 114 aligned / 5 mixed). The owner's manual pressure/hold observation remains a separate, unmeasured hypothesis. The signal-outlook read (re-run on n=200) still shows no directional edge after an 8/8 signal (pooled 48.5% [42–55] trade's way at 30m, median −0.02R; 48.0% [41–55] at 60m, median −0.12R; barrier-race target-first 30.8%/33.6% vs the 40% driftless reference). These are base rates for manual context, never a forecast, entry gate, sizing, or hold-past-stop input.


## 2026-10-25 02:55 UTC — §1 before the post-PR-#58 autosync reconciliation

**This is the complete HANDOFF §1 block as it stood for collection 334 (697 closed trades, structural-stop era n=200, before PR #58 merged and deployed via autosync `71317da` at 2026-10-25 02:48:12 UTC). Nothing below is current.**

### Replaced §1 block

## 1. Where things stand (as of **2026-10-25 — data collection 334; latest data through 2026-10-23 20:57 UTC**)

**Current stance (session refresh 2026-10-25 ~01:45 UTC; judgement recorded 2026-10-19 21:19 UTC):** paper-only; `engine.py` remains `TRADING_MODE = "FORWARD_TEST"`. No engine, filter, parameter, gate or deployment change was made in this session. The checked-in data is the latest available synced snapshot (autosync commit `fd7e5c4`, 2026-10-24 15:00 UTC), not a host heartbeat; production process/revision and any unsynced rows remain operator-only and unverified.

**The book:** **697 closed trades** (140W/301L/253BE/3TIME; 31.7% decisive [27.6–36.2]), engine ledger **$136.66**, true equity **$119.70**, net **−$659.10** at the assumed $0.40 round trip (−0.214R/trade on the report's mean-1R scale). **No paper trade is open** at the snapshot; the 20:57 bar is $3 996.21, ATR $1.24, RSI 71.4. Quote logging has **10/14 complete UTC days, 1/2 weekends**, median $0.55; the newest synced row is 2026-10-24 14:59:30 (Saturday — market-closed, frozen tick), so the sample is simply awaiting the next sync, and a 10-21 tick stall up to ~1 h is noted for the host health check. The $0.40 model stays registered until the 14-day/two-weekend target is met (`win_rate_report.py --spread`).

**The structural-stop evaluation was judged at its registered time gate (2026-10-19 21:00 UTC).** That judgement used the latest then-available snapshot, **n=139**; the n=150 arm was never reached, and under the registered "whichever comes first" wording the arm **lapsed with the gate** — later era growth is an observation, not a re-opened PASS/SCREEN judgement (see `docs/REVIEW-2026-10-20-post-gate-refresh.md`). The era has since grown to **n=200** (55W/90L/53BE/2TIME) on the post-gate rows. The mechanical guard still **PASSES**: 0 post-cutover stops inside the tested level, 83.5% level-bound, median risk 3.33 ATR, median clearance +0.50 ATR.

Readings on n=200 (observation only — the recorded decision is the n=139 one): SL/day **6.00**, SL share **45.00%** (≤47.0%), scratch share **26.50%**, gross R/trade **−0.052R**, decisive WR **37.93% [30.4–46.0]**. Gross era P&L **−$61.49** (net **−$141.49** at $0.40), drawdown $117.02. The recorded judgement still stands: **SCREEN MET, PASS NOT MET** on the sample the bar was judged on, and **no demonstrated edge**. Do not quote the grown-sample numbers as a verdict.

**The separate §7 closure-gap REVERT trigger remains FIRED — 3/2.** Counting a post-cutover trade open across a >5-minute log hole classified as a scheduled daily/weekly closure gives **3** (#595, #610, #687) vs threshold 2. None of the three reopened through its stop or exited worse; one stop was ratcheted to entry, no weekend closure has been ridden, and the tightest reopen headroom is #610 at +$4.15. The bar and counting rule are recorded in `docs/REVIEW-2026-10-19-struct-stop-judgement.md` §3; damage rows unchanged (see `tools/check_gap_rides.py`).

The pre-registered response is **REVERT with the gap guard first**; therefore the 0.25 ATR level test is not eligible. **The guard is now REGISTERED and IMPLEMENTED (2026-10-25, owner-approved)**: `docs/PREREG-2026-10-25-gap-guard-daily-closure.md` — 30-minute cutoff, **entries only** (no flattening), schedule derived from the observed price-log break (currently 20:58 → 22:00 UTC), fail-open when underivable; `engine.py` guards both trade paths before a trade number is assigned, smoke Scenario Z covers it (smoke PASSED, check_data 0 fail/8 warn, gap-ride count unchanged at 3/2). **Deploy is GATED (owner-approved) on an observed post-DST-transition broker offset** (window 10-25 01:00 → 11-01 06:00 UTC) — no deploy on a guessed UTC close. **Next eligible action:** once the guard is deployed, prepare the single-commit structural-stop revert in the registered order; verify fresh host data and the deployed executable before relying on either. Until then the checked-in engine still contains the structural stop and remains paper-only. The #697 duplicate-trade-number fix sits in commit `8d84dcf` on the session branch, **PR not created** pending the owner's say-so; the historical duplicate row was deliberately not renumbered.

**Ledger numbering finding (2026-10-25):** the synced ledger contains **two rows numbered #697** (the 10-23 11:17 BUY, SL −$8.70, and the 10-23 15:15 SELL, TIME −$0.36 — the SELL should have been #698). Root cause is a latent engine bug: on a restart while a trade is open, `restore_open_trade_from_status()` restores `current_trade_num` from `status.json` but **not** `next_trade_num`, and `trades.csv` rows are written only at close — so the trade opened next reuses the open trade's number. Same pattern as the long-standing duplicates #1/#2/#3 (09-04) and #171 (09-15). **No current metric or judgement is affected** (every tool is row-based; the balance chain and `status.json` agree); the ledger key is simply non-unique, and the bug will recur on the host at the next restart-with-open-trade until fixed. A two-line engine fix + smoke scenario is proposed in `docs/REVIEW-2026-10-25-duplicate-trade-number.md` §5; **not applied** — owner review pending, then a deploy decision.

**The dashboard pressure composite remains a side proxy, not a signal.** The current re-join at n=200 is still collinear with side and has no within-side `against` bucket (BUY 76 aligned / 5 mixed; SELL 114 aligned / 5 mixed). The owner's manual pressure/hold observation remains a separate, unmeasured hypothesis. The signal-outlook read (re-run on n=200) still shows no directional edge after an 8/8 signal (pooled 48.5% [42–55] trade's way at 30m, median −0.02R; 48.0% [41–55] at 60m, median −0.12R; barrier-race target-first 30.8%/33.6% vs the 40% driftless reference). These are base rates for manual context, never a forecast, entry gate, sizing, or hold-past-stop input.

---

## 2026-10-25 01:45 UTC — §1 before the 2026-10-25 session refresh

**This is the complete HANDOFF §1 block as it stood for the 2026-10-23 14:59 UTC snapshot (696 closed trades, structural-stop era n=199), superseded by the 2026-10-25 session refresh (697 closed, era n=200, duplicate #697 finding). Nothing below is current.**

### Replaced §1 block

## 1. Where things stand (as of **2026-10-23 — latest data through 14:59 UTC**)

**Current stance (session refresh; judgement recorded 2026-10-19 21:19 UTC):** paper-only; `engine.py` remains `TRADING_MODE = "FORWARD_TEST"`. No engine, filter, parameter, gate or deployment change was made in this session. The checked-in data is the latest available synced snapshot, not a host heartbeat; production process/revision and any unsynced rows remain operator-only and unverified.

**The book:** **696 closed trades** (140W/301L/253BE/2TIME; 31.7% decisive [27.6–36.2]), engine ledger **$137.02**, true equity **$120.06**, net **−$658.34** at the assumed $0.40 round trip (−0.215R/trade on the report's mean-1R scale). **No paper trade is open** at the snapshot; the 14:59 bar is $3 999.53, ATR $3.03, RSI 57.1. `data_collection` was `unknown` in older snapshots; the 324 collection here is the checked-in data. Quote logging has **9/14 complete UTC days, 1/2 weekends**, median $0.55; the latest report is STALE (newest row ~0.4 h old), so process health remains an ops check. The $0.40 model stays registered until the 14-day/two-weekend target is met (`win_rate_report.py --spread`).

**The structural-stop evaluation was judged at its registered time gate (2026-10-19 21:00 UTC).** That judgement used the latest then-available snapshot, **n=139**; the n=150 arm was never reached, and under the registered "whichever comes first" wording the arm **lapsed with the gate** — later era growth is an observation, not a re-opened PASS/SCREEN judgement (see `docs/REVIEW-2026-10-20-post-gate-refresh.md`). The era has since grown to **n=199** (55W/90L/53BE/1TIME) on the post-gate rows. The mechanical guard still **PASSES**: 0 post-cutover stops inside the tested level, 83.4% level-bound, median risk 3.32 ATR, median clearance +0.50 ATR.

Readings on n=199 (observation only — the recorded decision is the n=139 one): SL/day **6.00**, SL share **45.23%** (≤47.0%), scratch share **26.63%**, gross R/trade **−0.053R**, decisive WR **37.93% [30.4–46.0]**. Gross era P&L **−$61.13** (net **−$140.73** at $0.40), drawdown $117.02. The recorded judgement still stands: **SCREEN MET, PASS NOT MET** on the sample the bar was judged on, and **no demonstrated edge**. Do not quote the grown-sample numbers as a verdict.

**The separate §7 closure-gap REVERT trigger remains FIRED — now 3/2.** Counting a post-cutover trade open across a >5-minute log hole classified as a scheduled daily/weekly closure gives **3** (#595, #610, #687) vs threshold 2; #687 (SELL 2026-10-22 20:20→22:24, 124 min, SELL stop $4 029.78) is also post-cutover and daily-break, like #595/#610. Neither #595/#610 reopened through its stop or exited worse; one stop was ratcheted to entry, and no weekend closure has been ridden — #687 also reopened $4.46 above its SELL stop with $0.00 adverse past it. These damage facts do not add a condition to the registered count. The bar and counting rule are recorded in `docs/REVIEW-2026-10-19-struct-stop-judgement.md` §3; damage rows unchanged, count now 3/2 (see `tools/check_gap_rides.py`).

The pre-registered response is **REVERT with the gap guard first**; therefore the 0.25 ATR level test is not eligible. The guard is still not operationally specified (no approved cutoff or open-position policy), and the production host/data state is unverified. **The owner was asked directly on 2026-10-20 and chose to leave it undefined for now:** scope "leave it blocked for now", schedule source "not sure yet", cutoff 30 min *if* a window is ever adopted — a preference attached to no adopted scope, **not** an approved `N` (`docs/REVIEW-2026-10-20-post-gate-refresh.md` §4; do not re-ask the same questions). This session records the refreshed state but does **not** invent a guard, revert code, or deploy. **Next eligible action:** the owner's own dated pre-registration of the guard (including cutoff, schedule source, and whether it blocks new entries or also closes open paper positions), then a reviewed guard change and the prescribed revert in order; verify fresh host data and executable before any deployment. Until then, the checked-in engine still contains the structural stop and remains paper-only.

**Accounting incident reconciled (2026-10-19):** malformed rows #626–645 were quarantined from backed-up evidence using `tools/repair_phantom_ledger.py`; at that reconciliation the checked-in ledger held 657 valid closed trades and passed `check_data.py` (0 fail; 8 documented warnings). The raw-row reconciliation and evidence are in `docs/REVIEW-2026-10-19-negative-balance.md` and `incident_backups/`. **Host-side verification of the running executable/revision remains operator-only**; do not infer production process health from this checkout alone.

**The dashboard pressure composite remains a side proxy, not a signal.** The current re-join at n=199 is still collinear with side and has no within-side `against` bucket (BUY 76 aligned / 5 mixed; SELL 113 aligned / 5 mixed). The owner's manual pressure/hold observation remains a separate, unmeasured hypothesis. The signal-outlook read still shows no directional edge after an 8/8 signal (50.4% [42–59] trade-way at 30m, median +0.02R; 50.7% [42–59] at 60m at n=139). These are base rates for manual context, never a forecast, entry gate, sizing, or hold-past-stop input.

**Box theory (manual, unmeasured in the ledger):** asked 2026-10-20 whether boxes can be used for manual trades. Measured on the same tape (`tools/box_report.py`, `docs/ANALYSIS-2026-10-20-box-theory-manual-trading.md`): breakout and fade entries land on or below the driftless reference at both box sizes, and 74–75% of breaks close back inside within 15 min. **Verdict: box = a place to put a stop, not a signal.** Display/advice only — no gate, no runtime change; manual box trades are not in `trades.csv` and are not evidence until logged (bar: n≥100, positive after spread). The dashboard renders the same read in its **📦 Boxes & Timing** tab (`?tab=boxes`) — boxes, the seven-condition checklist, the setup card and the measured footer.

**Chart & Placement tab (2026-10-23, display-only, no deploy action yet):** a fourth dashboard tab
(`?tab=chart`, `chart.py`) draws the recent tape as candles (M1/M5/M15 toggle), overlays the same
`pressure.box_geometry()` levels the Boxes tab reads, shades the sessions and the engine's blackout
windows, and prints — per side — the entry, stop (outside the *far* box edge) and target (one box
width) with the spread as a share of R. It exists because the dashboard had no price chart at all and
because geometry, not prediction, is what survives in this repo's own measurements. **It adds no
indicator that has not been measured:** Fibonacci, pivots, round numbers, VWAP, volume profile,
trendlines, Ichimoku and MACD are deliberately absent (unmeasured, or undrawable on a tick-volume
feed, or subjective), and the tab says so in its own copy. The cost ruler is arithmetic only. Like
every other panel it is display-only: no gate, no order, no write, no `engine.py` import
(`docs/PROPOSAL-2026-10-23-manual-chart-tab.md`; tests `tools/test_manual_chart.py`, 32 hermetic).
The shipped defaults are M5 and 140 bars. Nothing here changes the open struct-stop window, the
fired §7 gap trigger, or any threshold in §4.

**Manual Scalping workspace — REMOVED 2026-10-23 (owner: "probably don't need the scalper tab any
more").** manual_scalp.py, scalp_template.py, docs/MANUAL-SCALPING.md, both test files, the four
`/scalp*` routes and the nav link are deleted; `GOLD_MANUAL_JOURNAL_FILE` is read by nothing. Any
host-local `manual_scalp_journal.json` is orphaned, not migrated — it was self-reported, never
broker-verified, and was explicitly not evidence. The measured reason the page is not a loss: its own
chart layer carries the finding that tight manual gold scalps lose on cost alone (`chart.py`), and the
v1 ledger puts the round trip at 14.0% of the median risk (19.5% on 20-bar box entries). Original
build note follows for archaeology only.

**Manual Scalping workspace (2026-10-23, dashboard + manual-journal write only; no engine change):**
the owner approved a separate manual page rather than crowding the bot tabs. **`/scalp`** now combines
the existing M5/M1/M15 chart and box levels, compact feed/session/risk/volatility/chop context, an
editable entry/stop/target + cash-risk + spread + contract calculator, and a separate decision journal.
It deliberately has **no auto-refresh**, so market refreshes cannot erase an editing ticket. Copying a
Chart & Placement BUY/SELL reference does not change its SKIP/WATCH verdict. The calculator charges the
round-trip spread on both legs, rounds lots **down** to the volume step, and the server recalculates every
submission and close. Defaults ($500 calculation balance, 1% risk, $0.55 spread, 100 oz/lot, 0.01 step)
are editable and **not broker-read**; the operator must verify the real contract/cost. **No order route
exists:** “Record externally taken” and “Record close” only journal self-reported external activity.
Rows are `SKIPPED` / `OPEN` / `CLOSED` in host-local, git-ignored **`manual_scalp_journal.json`**
(`GOLD_MANUAL_JOURNAL_FILE` overrides), never `trades.csv` or engine state. Writes are atomic, mode 0600;
corruption is shown as an error, never reset to empty. This is the one dashboard page that writes, and it
writes only that file; the existing bot panels remain read-only. Self-reported rows are not broker-verified
or evidence of edge; the ≥100-closed-trade, positive-after-cost review bar still applies. Full schema,
formulas and operating rules: docs/MANUAL-SCALPING.md (deleted). Tests: tools/test_manual_scalp.py
and tools/test_scalp_dashboard.py (both deleted; the route test hashed `trades.csv` before/after).
Autosync `DASH_CHANGED` now includes the dashboard helpers (`pressure.py`, `chart.py`, `manual_scalp.py`,
`scalp_template.py`) as well as `dashboard.py`; `CORE_CHANGED` and the engine remain untouched.

**Box watch, chop read and Telegram notifier (2026-10-21, display + tooling only):** asked whether the BUY/SELL watch cards could be improved, whether the tape is choppy, and for a Telegram message when the indicators line up. Three additions, all display-only: **(1)** a measured chop read (`pressure.box_chop`) — at the 14:59 snapshot **14 of 18 breaks in the last 24 h closed back inside within 15 min (78%) vs a 74% baseline**, so chop is *normal*, while the tape is genuinely range-bound (efficiency ratio 0.04/0.02) and the 20-bar box is compressed (3.0 ATR vs a 4.7 median); **(2)** retest tracking on a box **frozen at the break** (`pressure.box_retest`: `extended`/`retesting`/`held`/`failed`) — 94% of breaks are retested within 30 bars (median 3) and entering the held retest measured **59.0% vs a 57.2% reference, the same −$0.31/trade** as entering the break; **(3)** an optional Telegram notifier (`tools/box_alert.py`, `deploy/boxalert.service`) that sends one rate-limited message when the checklist, a fresh break, ≤10%-of-R geometry and no-chase all line up — measured volume **5.1/day** over a 7-day replay. **Both new reads were tested as filters and both came back negative** (a 10 pp "chop filter" found on overlapping events vanished and partly reversed under the one-position convention — the same trap as 09-28 pooled momentum). They gate nothing, they never touch `engine.py`, and the numbers travel with every read: `docs/ANALYSIS-2026-10-21-box-chop-retest-alerts.md`.

**Telegram routing (2026-10-23, message policy only — no engine logic, gate or parameter change):** the owner asked to keep Telegram for the indicator notices only. Measured on the 10 trading days to 10-23 the chat carried **≈82 messages/day (worst 101)**, of which **36.8/day were cooldown/blackout skip notices** and ≈5.1/day were the box-watch notice. Now: the engine's messages carry a kind and `GOLD_TELEGRAM_KINDS` in `/opt/gold/.env` selects them (unset = unchanged, recommended `none` or `feed,risk`); the autosync digest is routine-twice-daily (`GOLD_DIGEST_EVERY_HOURS=12`), silent, with a new `🧾 trades:` trade report, and **incidents still send immediately and buzz**; the optional box notifier also sends a **07:00 / 13:00 UTC session watch plan** (levels, both alert prices, blockers, measured context, no-edge footer). Expected traffic ≈7–9/day. This changes nothing about what the engine trades, and it does not loosen the alert rule — the plan and the notice both carry the measured 0-of-8 verdict. `docs/PROPOSAL-2026-10-23-telegram-routing.md`; smoke Scenario X.

**Journal + indicator audit (2026-10-23, display-only, no engine change):** owner asked for "more indicators?" and a self-journalling BUY/SELL tracker. **Shipped:** `tools/journal.py` — the self-journal (gross/net, BUY vs SELL, hour/session/weekday, RSI/ATR/wick/EMA geometry, streak, plus a lab that computes BB %B, MACD hist, Stoch %K, ADX, CCI, Donchian 20, ATR percentile, volume ratio, EMA slope, trend strength, BB width from the log alone). **Result on the live era (n=198, 38.2% dec):** no extra indicator clears the repo's adoption bar (n≥25, ≥5 pp, same direction within BUY and within SELL, holds in an up-tape subperiod, P/L/trade not worse than -$0.10). The two closest hints — **ATR percentile quiet <25th 55.6% vs volatile >75th 31.5% (Δ33.7 pp, p=0.014)** and **volume spike >1.3× 46.2% vs thin 20.5% (Δ24.7 pp, p=0.23; whole book 45.0% vs 20.5% p=0.031)** — are now shown as *context* in the dashboard Journal tab; volume is tick volume, not traded volume, so VWAP stays out. Other classics (Bollinger, MACD, Stoch, ADX, CCI, Donchian, BB width) test as side-proxies or noise. Audit doc: `docs/INDICATOR-AUDIT-2026-10-23.md`. **Dashboard Journal tab (display-only):** `pressure.journal_read()` + `pressure._extra_indicators_series()` wired into `dashboard.py` (`?tab=journal`), with gross vs net, buy vs sell bars, recent 30/10, session/ATR/hour splits, and last-bar BB/Stoch/ATR-pctile/MACD/Donchian reads. Like the Simple/Boxes/Chart tabs, a dashboard change restarts the dashboard only.

---

## 2026-10-21 11:59 UTC — §1 before the 11:59 UTC data refresh

**This is the complete HANDOFF §1 block as it stood for the 2026-10-20 08:59 UTC snapshot (644 closed trades, structural-stop era n=147), superseded by the 2026-10-21 11:59 UTC refresh (657 closed trades, era n=160). Nothing below is current.**

### Replaced §1 block

## 1. Where things stand (as of **2026-10-20 — data collection 294; latest data through 08:59 UTC**)

**Current stance (post-gate data refresh; judgement recorded 2026-10-19 21:19 UTC):** paper-only; `engine.py` remains `TRADING_MODE = "FORWARD_TEST"`. No engine, filter, parameter, gate or deployment change was made in this refresh. The checked-in data is the latest available synced snapshot, not a host heartbeat; production process/revision and any unsynced rows remain operator-only and unverified.

**The book:** **644 closed trades** (128W/277L/237BE/2TIME; 31.6% decisive), engine ledger **$174.73**, true equity **$157.76**, net **−$599.84** at the assumed $0.40 round trip. One paper trade is open in the checked-in status: **SELL #646 @ $4120.28** (stop $4127.65, TP $4109.22, no BE armed). Quote logging has 6.7 days (6/14 complete UTC days, 1/2 weekends) and a first-look median $0.55 spread/round trip; the 14-day/two-weekend target is not met, so $0.40 remains the registered cost assumption.

**The structural-stop evaluation was judged at its registered time gate (2026-10-19 21:00 UTC).** That judgement used the latest then-available snapshot, **n=139**; the n=150 arm was never reached, and under the registered "whichever comes first" wording the arm **lapsed with the gate** — later era growth is an observation, not a re-opened PASS/SCREEN judgement (see `docs/REVIEW-2026-10-20-post-gate-refresh.md`). The era has since grown to **n=147** (43W/66L/37BE/1TIME; 12 entry dates) on the post-gate rows. The mechanical guard still **PASSES**: 0 post-cutover stops inside the tested level, 81.6% level-bound, median clearance +0.50 ATR, median risk 3.29 ATR.

Post-gate readings on n=147 (observation only — the recorded decision is the n=139 one): SL/day **5.50**, SL share **44.90%** (≤47.0%), scratch share **25.17%**, gross R/trade **−0.028R**, decisive WR **39.45% [30.8–48.8]**. Gross era P&L is **−$23.43**; at the assumed $0.40 round trip it is about **−$82 (−0.098R/trade)**. The recorded judgement still stands: **SCREEN MET, PASS NOT MET** on the sample the bar was judged on, and **no demonstrated edge**. Do not quote the grown-sample numbers as a verdict.

**The separate §7 closure-gap REVERT trigger remains FIRED.** Counting a post-cutover trade open across a >5-minute log hole classified as a scheduled daily/weekly closure gives **2/2** (#595, #610); the eight post-gate trades added **no** new ride. Neither ride reopened through its stop or exited worse; one stop was ratcheted to entry, and no weekend closure has been ridden. These damage facts do not add a condition to the registered count. The bar and counting rule are recorded in `docs/REVIEW-2026-10-19-struct-stop-judgement.md` §3.

The pre-registered response is **REVERT with the gap guard first**; therefore the 0.25 ATR level test is not eligible. The guard is still not operationally specified (no approved cutoff or open-position policy), and the production host/data state is unverified. **The owner was asked directly on 2026-10-20 and chose to leave it undefined for now:** scope "leave it blocked for now", schedule source "not sure yet", cutoff 30 min *if* a window is ever adopted — a preference attached to no adopted scope, **not** an approved `N` (`docs/REVIEW-2026-10-20-post-gate-refresh.md` §4; do not re-ask the same questions). This session records the refreshed state but does **not** invent a guard, revert code, or deploy. **Next eligible action:** the owner's own dated pre-registration of the guard (including cutoff, schedule source, and whether it blocks new entries or also closes open paper positions), then a reviewed guard change and the prescribed revert in order; verify fresh host data and executable before any deployment. Until then, the checked-in engine still contains the structural stop and remains paper-only.

**Accounting incident reconciled (2026-10-19):** malformed rows #626–645 were quarantined from backed-up evidence using `tools/repair_phantom_ledger.py`; the checked-in ledger is now 644 valid closed trades and passes `check_data.py` (0 fail; 8 documented warnings). The raw-row reconciliation and evidence are in `docs/REVIEW-2026-10-19-negative-balance.md` and `incident_backups/`. **Host-side verification of the running executable/revision remains operator-only**; do not infer production process health from this checkout alone.

**The dashboard pressure composite remains a side proxy, not a signal.** The re-join at n=147 is still collinear with side and has no within-side `against` bucket (BUY 63 aligned / 4 mixed; SELL 77 aligned / 3 mixed). The owner's manual pressure/hold observation remains a separate, unmeasured hypothesis. The signal-outlook read still shows no directional edge after an 8/8 signal (50.4% [42–59] trade-way at 30m, median +0.02R; 50.7% [42–59] at 60m at n=139). These are base rates for manual context, never a forecast, entry gate, sizing, or hold-past-stop input.

**Box theory (manual, unmeasured in the ledger):** asked 2026-10-20 whether boxes can be used for manual trades. Measured on the same tape (`tools/box_report.py`, `docs/ANALYSIS-2026-10-20-box-theory-manual-trading.md`): breakout and fade entries land on or below the driftless reference at both box sizes, and 74–75% of breaks close back inside within 15 min. **Verdict: box = a place to put a stop, not a signal.** Display/advice only — no gate, no runtime change; manual box trades are not in `trades.csv` and are not evidence until logged (bar: n≥100, positive after spread). The dashboard renders the same read in its **📦 Boxes & Timing** tab (`?tab=boxes`) — boxes, the seven-condition checklist, the setup card and the measured footer.


## 2026-10-20 11:57 UTC — §1 before the post-gate data refresh

**This is the complete HANDOFF §1 block as it stood for the 2026-10-19 18:10 UTC snapshot (636 closes, structural-stop n=139), written just after the 21:19 judgement.** Superseded on 2026-10-20 when the synced data reached 08:59 UTC with 644 closes and the era at n=147 — see `docs/REVIEW-2026-10-20-post-gate-refresh.md`. Nothing below is current.

### Replaced §1 block

## 1. Where things stand (as of **2026-10-19 — latest data through 18:10 UTC**)

**Current stance (judgement recorded 2026-10-19 21:19 UTC; latest synced data to 18:10 UTC):** paper-only; `engine.py` remains `TRADING_MODE = "FORWARD_TEST"`. No engine, filter, parameter, gate or deployment change was made. The checked-in data is the latest available snapshot, not a host heartbeat; production process/revision and any unsynced rows after 18:10 remain operator-only and unverified.

**The book:** **636 closed trades** (124W/276L/234BE/2TIME; 31.0% decisive), engine ledger **$142.16**, true equity **$125.18**, net **−$629.22** at the assumed $0.40 round trip. No open trade in the checked-in status. Quote logging has 6.1 days (5/14 complete UTC days, 1/2 weekends) and a first-look median $0.55 spread/round trip; the sample target is not met, so $0.40 remains the registered cost assumption.

**The structural-stop evaluation reached its registered time gate at 21:00 UTC.** The latest checked-in snapshot is still through 18:10 UTC: **n=139** (39W/65L/34BE/1TIME; 11 entry dates), so the n=150 arm was not reached. The mechanical guard passes: 0 post-cutover stops inside the tested level, 81.3% level-bound, median clearance +0.50 ATR, median risk 3.27 ATR. Replay calibration is 99.8% on the 0.75R master and 99.7% on max-hold.

The registered **SCREEN MET** on that snapshot: SL/day **5.91**, SL share **46.76%** (≤47.0%), scratch share **24.46%**, gross R/trade **−0.071R**, decisive WR **37.50% [28.8–47.1]**. **PASS was not met**: n=139 <150 and the Wilson 95% lower bound 28.8% is not >32.1%. Gross era P&L is **−$56.01**; at the assumed $0.40 round trip it is **−$111.61 (−0.142R/trade)**. There is no demonstrated edge.

**The separate §7 closure-gap REVERT trigger FIRED.** Counting a post-cutover trade open across a >5-minute log hole classified as a scheduled daily/weekly closure gives **2/2** (#595, #610). Neither reopened through its stop or exited worse; one stop was ratcheted to entry, and no weekend closure was ridden. These damage facts do not add a condition to the registered count. The bar and counting rule are recorded in `docs/REVIEW-2026-10-19-struct-stop-judgement.md` §3.

The pre-registered response is **REVERT with the gap guard first**; therefore the 0.25 ATR level test is not eligible. The guard is not operationally specified (no approved cutoff or open-position policy), and the production host/data state is unverified. This session records the fired trigger but does **not** invent a guard, revert code, or deploy. **Next eligible action:** owner-defined and dated pre-registration of the guard (including cutoff, schedule source, and whether it blocks new entries or also closes open paper positions), then a reviewed guard change and the prescribed revert in order; verify fresh host data and executable before any deployment. Until then, the checked-in engine still contains the structural stop and remains paper-only.

**Accounting incident reconciled (2026-10-19):** malformed rows #626–645 were quarantined from backed-up evidence using `tools/repair_phantom_ledger.py`; the checked-in ledger has advanced to 636 valid closed trades and passes `check_data.py` (0 fail; 8 documented warnings). The raw-row reconciliation and evidence are in `docs/REVIEW-2026-10-19-negative-balance.md` and `incident_backups/`. **Host-side verification of the running executable/revision remains operator-only**; do not infer production process health from this checkout alone.

**The dashboard pressure composite remains a side proxy, not a signal.** The latest re-join at n=139 is still collinear with side and has no within-side `against` bucket. The owner's manual pressure/hold observation remains a separate, unmeasured hypothesis. The signal-outlook re-read at n=139 still shows no directional edge after an 8/8 signal: 50.4% [42–59] trade-way at 30m (median +0.02R) and 50.7% [42–59] at 60m. These are base rates for manual context, never a forecast, entry gate, sizing, or hold-past-stop input.

**Box theory (manual, unmeasured in the ledger):** asked 2026-10-20 whether boxes can be used for manual trades. Measured on the same tape (`tools/box_report.py`, `docs/ANALYSIS-2026-10-20-box-theory-manual-trading.md`): breakout and fade entries land on or below the driftless reference at both box sizes, and 74–75% of breaks close back inside within 15 min. **Verdict: box = a place to put a stop, not a signal.** Display/advice only — no gate, no runtime change; manual box trades are not in `trades.csv` and are not evidence until logged (bar: n≥100, positive after spread). The dashboard renders the same read in its **📦 Boxes & Timing** tab (`?tab=boxes`) — boxes, the seven-condition checklist, the setup card and the measured footer.

---

## 2026-10-19 21:19 UTC — §1 before the scheduled structural-stop judgement

**This is the complete HANDOFF §1 block as it stood for the latest checked-in data snapshot (log to 2026-10-19 18:10 UTC, 636 closes, structural-stop n=139), before the 21:00 UTC judgement was recorded.** The snapshot and interim state are historical; the current state is in HANDOFF §1 and the judgement is in `docs/REVIEW-2026-10-19-struct-stop-judgement.md`.

### Replaced §1 block

## 1. Where things stand (as of **2026-10-19 — data collection 287**)

**Current stance (2026-10-19, checked-in data to 18:10 UTC):** paper-only; `engine.py` remains `TRADING_MODE = "FORWARD_TEST"`. Dashboard context and signal-outlook panels are display-only; this refresh makes no runtime or strategy change.

**The book:** **636 closed trades** (124W/276L/234BE/2TIME; 31.0% decisive), engine ledger **$142.16**, true equity **$125.18**, net **−$629.22** at the assumed $0.40 round trip. No open trade in the checked-in status. The quote logger has collected 6.1 days (5 complete UTC days, 1/2 complete weekends), with a first-look median $0.55 spread/round trip; its 14-day/two-weekend target is not met, so $0.40 remains the registered cost assumption.

**The only open experiment** is the un-stacked structural stop (entries ≥ **2026-10-06 03:00 UTC**): **n=139** (39W/65L/34BE/1TIME), 11 entry dates. Mechanical guard **PASS**: zero stops inside the tested level; 81.3% level-bound, median clearance +0.50 ATR, median risk 3.27 ATR.

The latest interim read now has the full registered **SCREEN MET**: SL/day **5.91**, SL share **46.76%** (≤47.0%), scratch share **24.46%**, gross R/trade **−0.071R**, decisive WR **37.50% [28.8–47.1]**. This is not yet a PASS or the scheduled confirmatory judgement: PASS additionally requires **n≥150** and Wilson 95% lower bound **>32.1%**; at n=139 the lower bound is 28.8%, with 11 trades to n=150. Original thresholds remain binding.

**The §7 closure-gap revert trigger remains at its threshold** — 2 of 2 post-cutover rides across daily closures (#595 on 10-14 and #610 on 10-15). Neither reopen gapped through the stop; neither exit printed worse than its stop/target; no weekend closure was ridden, and measured gap damage remains $0.00. The counting rule and trigger status must be explicitly resolved first at the scheduled judgement. Evidence: `docs/REVIEW-2026-10-19-struct-stop-screen.md` §3; reproduce with `python3 tools/check_gap_rides.py`.

**Next eligible action:** the confirmatory judgement at **2026-10-19 21:00 UTC** or n=150, whichever comes first. Resolve the gap trigger and record the counting rule first; re-run the structural-stop guard, `strategy_lab.py --calib-only`, and `check_gap_rides.py`; then record the registered screen/PASS/revert decision. The already-registered 0.25 ATR level test remains blocked until that judgement permits it. No runtime rule changed in this refresh.

**Accounting incident reconciled (2026-10-19):** malformed rows #626–645 were quarantined from backed-up evidence using `tools/repair_phantom_ledger.py`; the checked-in ledger has advanced to 636 valid closed trades and passes `check_data.py` (0 fail; 8 documented warnings). The raw-row reconciliation and evidence are in `docs/REVIEW-2026-10-19-negative-balance.md` and `incident_backups/`. **Host-side verification of the running executable/revision remains operator-only**; do not infer production process health from this checkout alone.

**The dashboard pressure composite remains a side proxy, not a signal.** The latest re-join at n=139 is still collinear with side and has no within-side `against` bucket. The owner's manual pressure/hold observation remains a separate, unmeasured hypothesis. The signal-outlook re-read at n=139 still shows no directional edge after an 8/8 signal: 50.4% [42–59] trade-way at 30m (median +0.02R) and 50.7% [42–59] at 60m. These are base rates for manual context, never a forecast, entry gate, sizing, or hold-past-stop input.

### Definitions (binding)

| Term | Meaning |
|------|---------|
| **Decisive WR** | TP / (TP + SL). **Excludes** BE and TIME. |
| **BE exit** | Scratch: SL was ratcheted to entry; P&L ≈ $0. Neutral for WR, cooldown, daily breaker. |
| **TIME exit** | Max-hold close (`MAX_HOLD_MINUTES`). Neutral bucket like BE (own counter; excluded from decisive WR; ignored by SL streak / daily breaker). |
| **0.75R era** | Entries with `Entry_Time ≥ 2026-09-15 06:00 UTC` (PR #9 deploy). |
| **Max-hold era** | Entries after max-hold deploy (~2026-09-21 06:00 UTC autosync). **No counter reset** — falsification bar stays on the whole 0.75R book. |
| **Ratchet geometry** | Reconstruct original SL/TP from `ATR_At_Entry` when `Stop_Loss == Entry_Price` (never key only on `Exit_Reason == "BE"` — some TPs also show that geometry). |
| **R/trade (Rmult)** | `Profit ÷ actual risk`. Actual risk = \|Entry − Stop\|, recovered from the **reward leg** (`\|TP − Entry\| ÷ 1.5`) on rows whose stop was ratcheted to entry — never from `Exit_Reason == "BE"` alone. `tools/strategy_lab.py` and `tools/win_rate_report.py` both do this. **Backward-compatible:** before 2026-10-05 the engine always set risk = 2·ATR, so `Profit ÷ (2·ATR_At_Entry)` gives the identical number on every historical row (that was the definition used in REVIEW-2026-10-05); the two only diverge once `SL_CLEAR_ATR` can bind. |
| **Structural stop / level-bound** | The stop is set by the 20-bar level rather than by `ATR_SL_MULT·ATR` (replay share under the new rule: **80.2%**). Checkable on any era with `tools/check_structural_stop.py`. |
| **Clearance** | ATR by which the stop sits BEYOND the tested level (positive = the level must break for the stop to print). Pre-2026-10-05 median was **−0.42 ATR** (i.e. inside, stop fires on a retest); the rule requires ≥ 0 always and ≥ `SL_CLEAR_ATR` when level-bound. |
| **Session band** | Entry hour in UTC: "Asia/rollover" = 23:00–06:59; "London/NY" = 07:00–22:59. Named 2026-10-05 §5a; **downgraded later the same day** — costed/cascade-aware replay shows the gap collapses from 0.268R to 0.085R once the stop is structural (it was a proxy for stop geometry). Never a live gate. |
| **Struct-stop era** | Entries ≥ **2026-10-06 03:00 UTC** (`strategy_lab.LIVE_CUTOVER` — the autosync deploy time; the 10-05 21:00 in older text was the plan, corrected 10-13). A real isolation window (the rule changed), unlike the max-hold deploy which did not reset the counter. Judge per `docs/ANALYSIS-2026-10-05-stop-loss-geometry.md` §7 at n≥100; n<60 is not a result in either direction. |

## 2026-10-19 18:10 UTC — §1 before the 636-trade refresh

**This is the complete HANDOFF §1 block as it stood at the 2026-10-19 11:59 UTC snapshot** (data collection 282), moved here when §1 was refreshed in place under HANDOFF §11 rule 5. These numbers and the n=133 screen status are historical; the current state is in HANDOFF §1.

### Replaced §1 block

## 1. Where things stand (as of **2026-10-19 — data collection 282**)

**Current stance (2026-10-19, data to 11:59 UTC):** paper-only; `engine.py` remains
`TRADING_MODE = "FORWARD_TEST"`. Dashboard-only PR adds risk now, market map and
costed evidence; see `docs/ANALYSIS-2026-10-19-dashboard-context.md` for scope. **New:** a **Simple Summary** tab (`pressure.py` volatility guard) translates ATR/spread/blackout/cooldown/breaker/closure/gaps into `🟢 Calm / 🟡 Caution / 🔴 Pause (avoid trading if volatile)` in plain English — display-only, never a gate.

**The book:** **630 closed trades** (123W/276L/229BE/2TIME; 30.8% decisive), engine ledger
**$137.42**, true equity $120.44, net **−$631.56** at the assumed $0.40 round trip.
No open trade in the checked-in status. Quote sample remains insufficient to replace
that registered assumption (last full review: 5 complete days, 1 weekend).

**The only open experiment** is the un-stacked structural stop (entries ≥
**2026-10-06 03:00 UTC**): **n=133** (38W/65L/29BE/1TIME), 11 entry dates.
Mechanical guard PASS, zero stops inside the tested level. Screen remains **NOT MET**:
SL share **48.87% > 47.0%**. Other screen checks pass: SL/day 5.91, scratch 21.80%,
gross R/trade −0.080R, decisive WR 36.89% [28.2–46.5]. This dashboard work does not
judge or modify the experiment; the scheduled review and original thresholds still govern.

**The §7 closure-gap revert trigger is AT its threshold — 2 of 2 post-cutover rides over a daily market
closure** (#595 on 10-14, #610 on 10-15; no weekend closure has been ridden, neither stop gapped
through, $0.00 of gap damage so far). It is the **first item of the 21:00 judgement**, and the counting
rule must be recorded there. Evidence and the decision procedure:
`docs/REVIEW-2026-10-19-struct-stop-screen.md` §3; the count is reproducible with
`python3 tools/check_gap_rides.py` (new, read-only).

**Next eligible action:** the confirmatory judgement at **2026-10-19 21:00 UTC** (or n=150, whichever
comes first), in §7 order — **(0)** resolve the gap trigger, **(a)** re-run the guard + `--calib-only` +
`check_gap_rides.py`, **(b)** judge B/C, **(c)** only then consider the already-registered 0.25 ATR level
test. **No runtime rule was changed in the 10-19 sessions**; the level test stays blocked behind it.

**Accounting incident reconciled (2026-10-19):** twenty invalid rows (#626–645, 2026-10-18 23:05 –
2026-10-19 02:23 UTC) had blank Entry_Time and zero Take_Profit, covering BUY TP and SELL TP/BE/SL
variants; raw equity **−$58,393.96** was phantom accounting (twenty rows booked **−$58,544.65** from the
$150.69 reference). Last valid ledger balance: **$150.69** after #625. Raw counts were 644 rows / 138 TP;
the valid subset **624 rows / 122 TP** is restored via quarantine. The 20-row suffix was quarantined with
continuity + status/numbering checks (`tools/repair_phantom_ledger.py`); the reconciled ledger passes
`check_data.py` (0 fail) and `check_structural_stop.py` PASS (n=127) still holds. See `incident_backups/`
for the quarantined evidence and `docs/REVIEW-2026-10-19-negative-balance.md` for the incident record.
**Host-side verification is still open and operator-only**: the checked-in risk-sizer correction passes
the smoke tests, but production deployment/process identity is **unverified** — do not assume the forward
stream is healthy.

**The dashboard pressure composite remains a side proxy, not a signal** (calibration: collinear with
side, no within-side contrast). The owner's manual pressure/hold observation is a separate, unmeasured
research hypothesis; do not change engine behavior from it. The owner's "where is it headed on a very
strong signal?" question is now measured (`docs/ANALYSIS-2026-10-19-signal-outlook.md`, dashboard 🧭
panel, `tools/signal_outlook.py`): after an 8/8 taken signal the 15–60 min direction is a **coin flip**
(pooled 48.9% [41–57] @30m, live era) with a wide two-sided cone — the outlook is base rates + barrier
odds for manual supervision, **never a forecast, gate, sizing or hold-past-stop input**.

## 2026-10-19 — §1 as it stood before the 10-19 early sessions (numbers as of data collection 276–279)

**This is HANDOFF §1 exactly as it stood between the 2026-10-17 session and the 2026-10-19 early
sessions**, moved here on 2026-10-19 when §1 was rewritten in place (HANDOFF §11 rule 5). **Nothing here
is current** — the numbers are as of data collection 276–279 (log to 2026-10-19 02:59 UTC) and the
struct-stop judgement it points at (2026-10-19 21:00 UTC) has not happened yet. What still matters has
been carried forward into HANDOFF §1/§4/§5/§6, into the era timeline, and into
`docs/REVIEW-2026-10-19-struct-stop-screen.md`.

### The §1 prose that was replaced (2026-10-19, before this session)

### §1 as written (2026-10-19, before the early sessions) (as of **2026-10-19 — data collection 276**)

**Current stance (2026-10-19):** paper-only; `engine.py` remains `TRADING_MODE = "FORWARD_TEST"`.
**Accounting incident reconciled (2026-10-19):** twenty invalid rows (#626–645,
2026-10-18 23:05 – 2026-10-19 02:23 UTC) had blank Entry_Time and zero Take_Profit,
covering BUY TP and SELL TP/BE/SL variants; raw equity **−$58,393.96** was phantom
accounting (twenty rows booked **−$58,544.65** from the $150.69 reference). Last
valid ledger balance: **$150.69** after #625. Raw counts were 644 rows / 138 TP;
valid subset **624 rows / 122 TP** is restored via quarantine. The 20-row suffix was
quarantined with continuity + status/numbering checks (see `tools/repair_phantom_ledger.py`);
the reconciled ledger is **624 rows, 122W/271L/229BE/2TIME, $150.69** and passes
`check_data.py` (0 fail). `check_structural_stop.py` PASS (n=127) still holds.
Snapshot now reflects the reconciled state; see `incident_backups/` for the quarantined
evidence and `docs/REVIEW-2026-10-19-negative-balance.md` for prior incident context.
status ledger with validated replay-loader metrics; FRESH does not mean data integrity passed.
The checked-in risk-sizer correction passes smoke tests, but production deployment/process
identity is **unverified**; do not assume the forward stream is healthy.
See `docs/REVIEW-2026-10-19-negative-balance.md` for evidence and recovery prerequisites.
The book has **624 closed trades** (122W/271L/229BE/2TIME; 31.0% decisive) and remains negative at
the assumed $0.40 round-trip cost. The only open forward-test experiment is the un-stacked structural
stop (127 trades since 2026-10-06 03:00 UTC). Its geometry check passes with zero stops inside the
level, but the screen is **not met**: the current SL share is 47.24% against a strict ≤47.0% bar;
the other four screen measures pass. Review at 2026-10-19 21:00 UTC or n=150, whichever comes first.
The dashboard pressure composite remains a **side proxy, not a signal**. The owner's manual
pressure/hold observation is a separate, unmeasured research hypothesis; do not change engine behavior
from it.

### The dated §1 blocks that moved out (10-16, the n=120 look, 10-17)

### 2026-10-16 — dashboard market-context layer (display-only, **no runtime change**)

- **What shipped on the branch:** `pressure.py` (new read-only module), `tools/pressure_report.py`
  (new CLI), `dashboard.py` panels + a read-only context layer, `tools/smoke_test.py` **Scenario U**
  (45 checks), `docs/ANALYSIS-2026-10-16-dashboard-pressure.md`, README/HANDOFF. **`engine.py`,
  `trade_filter.py`, every parameter, gate, exit and the autosync/deploy path: untouched.** Autosync
  classifies a `dashboard.py` change as `DASH_CHANGED` — dashboard restart only, never the engine
  (`docs/AUTOSYNC.md`).
- **The gauge, and the trap it survived.** The tape composite (60 bars: volume-weighted flow 0.30,
  60-bar momentum 0.20, EMA50−EMA200 0.20, EMA50 30-bar slope 0.15, RSI posture 0.15) reads
  **BUY 71.9% / SELL 28.1%** ("Tape pushed UP hard") at the last bar. But the trend gate makes
  direction ≈ side (§2), so the composite was **measured before being trusted**: joined to every
  entry in the struct-stop era (n=120) and the max-hold era (n=347), bucketed on one pre-specified
  split per side. Verdict in both eras: **"collinear with side — not separable within-side"** —
  buy-pressure at entry spans BUY 49–81 (median 75) and SELL 14–42 (median 22), and the `against`
  bucket has **0 trades on either side in either era**. It is context, not a gate, and the dashboard
  prints that verdict from a live re-join (10-min cache) instead of a hand-typed note.
- **What the panel actually answers** (the useful part): *would the engine take this bar, and if not,
  what is the first thing missing* (BUY 6/8 gates at the last bar — failing the ≥38% rejection wick and
  the 1.10–4.50 ATR bounds); *is price at a level at all* (floor $4181.23 / ceiling $4187.24, price
  $4188.62 = **above the range**, floor 7.62 ATR below price); *what would the live rule risk*
  (level-bound BUY stop $7.88 = 3.9 ATR, TP $4200.43; SELL $1.94); *do the risk gates even allow it*
  (no blackout now, next NY pre-market 12:25 UTC; SL cooldown clear; 2/10 daily SLs; 19 blocked
  setups in the last 24 h — 12 cooldown, 7 blackout); and *is the data alive* (last bar, open-market
  gaps in the unit the 09-29 review used).
- **Honesty mechanics, all machine-checked.** Scenario U pins every mirrored threshold to
  `engine.py`/`trade_filter.py` and the §7 thresholds to the 10-05 analysis doc (the dashboard must
  **never** import the engine, and must not drift from it either), pins `STRUCT_STOP_CUTOVER` to
  `strategy_lab.LIVE_CUTOVER`, proves `pressure.py` is read-only + stdlib-only by AST, and asserts the
  behaviour that matters: the 20-bar level is the engine's previous-20-bars rule, risk comes from the
  reward leg, a weekend close is **not** an outage while an open-market stall **is** (open-market
  minutes — the live log reproduces the 09-29 stall as 284 open minutes), and the §7 card reports
  SCREEN/PASS/REVERT exactly as written. The panel's R/trade reproduces `win_rate_report.py`'s cost
  view to the digit (struct-stop era **−0.053R** = $/trade ÷ mean 1R $5.74, @0.00 spread).

### Struct-stop era at the n=120 look (unchanged bar, **not yet a judgement**)

- **All five §7 screen checks are inside their bars** at n=120 (10 session dates, entries ≥ 2026-10-06
  03:00 UTC): B1 SL/day **5.60** (≤6.5 ✔) · B2 SL share **46.7%** (≤47% ✔ — **0.3 pp of headroom**,
  was 47.7% on 10-15) · B3 scratch **22.5%** (≤35% ✔) · C1 R/trade **−0.053** (≥−0.10 ✔) ·
  C2 decisive WR **39.1%** CI[29.8,49.3] (≥36% ✔). Geometry: A4 level-bound **83.3%** (70–90 ✔),
  A5 median risk **3.27 ATR** (2.7–3.5 ✔). Revert triggers **clear** (R −0.053 vs ≤−0.20; avg SL
  $5.92 vs >$8.60; era DD $91.35 vs >$250). Status: **SCREEN MET — 30 trades short of PASS**
  (PASS needs n≥150 **and** Wilson LB >32.1%).
- **Guard green:** `check_structural_stop.py` → **PASS**, struct-stop cutover n=120, **0 stops inside
  the level**, median clearance +0.50 ATR, boundary bracket confirmed (#498 02:39:09 old rule →
  #499 03:33:05 new rule). `strategy_lab --calib-only` recall **100.0/100.0**.
- **Still not a result.** Gross expectancy is still negative, the window's judgement is the scheduled
  **2026-10-19 21:00 UTC review** (or n=150), and its thresholds are exactly as written on 10-05.
  The 10-16 dashboard work is display-only and deliberately does **not** touch that window.
- **Quote logger** collected 2/14 days (median spread **$0.55**/oz, p95 $0.58; report flags STALE when
  the newest row is >1 h old). The $0.40 round trip remains an assumption until 14 days incl. two
  weekends land; `win_rate_report.py --spread` / `strategy_lab.py --cost` re-cost the book meanwhile.
- **No open trade.** Last closed **#617 BUY TP +$6.64**; #618 BUY SL −$8.87 (live rule, 3.24 ATR risk).
  Skips total 1,413 rows (19 in the last 24 h).

### 2026-10-17 — risk sizer + gates (merged, **deployed**, then corrected in place)

- **Deployed into a closed market.** PR #34 merged 2026-10-16 22:54:47; autosync `d5b81151`
  deployed it **2026-10-16 23:01:54 UTC** (engine restarted 23:02:09) — the §7/§10 rule dates a
  runtime change from its deploy, so that is the cutover for this change too. Gold had closed at
  20:57 UTC, so **no trade ran under it**: the ledger is 624 closed and the struct-stop era is
  still n=127. The first bar it could have acted on is the **Sunday 10-18 reopen**.
- **Three defects, found by measuring the deployed code against its own claim, all corrected in
  the follow-up commit below.** (1) The sizer sized off `self.balance` — the **paper ledger**
  ($150.69), not a broker account — so its "skip below `volume_min`" rule bit the forward test:
  replayed on the era's own 127 entries it skips **76.4%** at the era's rolling balance and
  **84–91%** at $180/$151, while at the $500 ledger start it would instead have sized **0.02** lots
  on 16/127 (128/449 in the 0.75R book). It is a flow stop and a confound, not the R-invariant
  no-op PR #34 claimed: per-trade R is preserved, but the entry stream, the cascade and n are not.
  (2) `execute_simulated_trade` armed the state machine *before* the sizer check and its refuse
  branch returned without clearing it, leaving the previous trade's SL/TP armed against the new
  entry price — the next candle then **logged a trade that was never taken** (reproduced
  hermetically). (3) The LIVE path fell back to the paper ledger when `account_info()` was
  unavailable, and its "Sending:" log printed `LOT_SIZE` instead of the sized volume.
- **What the correction does (one commit, no strategy/param change).** `size_lots()` becomes
  **LIVE-only** — with no broker account it returns `LOT_SIZE`, so the **paper book is
  byte-identical to pre-PR-34** and the struct-stop window is un-stacked again; the trade is
  committed **atomically** (size → refuse → arm), so a skip leaves no position, no trade number
  and no stale SL/TP; LIVE refuses the order when `account_info()` is unavailable. **The FOMC
  17:55–18:30 blackout is reverted** (blackouts are frozen by §6.1, and the window changed the
  entry stream the 10-19 judgement is taken on: it blocked 3 of 127 era entries, +$15.80, moving
  era R/trade by **~0.023R**, roughly a quarter of the headroom to the −0.10R bar) — re-register
  it after 2026-10-19. `MIN_SPREAD_POINTS` stays (LIVE-only, so paper-inert). `ATR_SL_MULT` /
  `RR_TARGET` / `SL_CLEAR_ATR` untouched; the 1:2 target stays blocked until 10-19 (§6.1).
- **Deploy gate now covers it.** `tools/smoke_test.py` **Scenario V** (paper lot parity, LIVE
  sizing arithmetic at $180.15/$2,400, the skip-path invariant, the frozen 4-window blackout list
  + a positive control). PR #34 shipped with **zero** smoke coverage of its own code — Scenario U
  only pinned the dashboard mirrors.
- **No new era boundary.** The paper book takes the same trades at the same lot as pre-PR-34, so the
  struct-stop window (entries ≥ 2026-10-06 03:00 UTC) continues **without an isolation break** — this
  commit's own deploy time is not a cutover, and nothing is re-sliced (§7, §11 rule 3).
- **Current struct-stop screen at n=127: NOT MET.** The mechanical geometry check passes (0 stops
  inside their level); four of the five screen measures are inside their bars, but SL share is
  **47.24% vs the strict ≤47.0% limit**. Do not round this up to a pass. The remaining review is
  2026-10-19 21:00 UTC or n=150, whichever comes first; PASS still requires n≥150 and Wilson LB
  >32.1%. **Deferred:** the weekend / flat-before-close gate (§6.3(h), separate post-10-19 PR).
  Pre-registration + erratum: `docs/PREREG-2026-10-17-risk-sizer.md`.

**Dated session history is in `docs/HANDOFF-HISTORY.md`** (append-only, newest first): §1 as it stood on
10-15, the 10-13 tooling session, the 10-05 state block, the 09-29 feed outage, and the stances as
written then. §1 is current-state only — see §11 rule 5.

## 2026-10-15 — data refresh + struct-stop era past the n≥100 screen; HANDOFF restored

**This is HANDOFF §1 exactly as it stood on 2026-10-15**, moved here on 2026-10-16 when §1 was
rewritten in place (HANDOFF §11 rule 5). **Nothing here is current.** The numbers are as of
data collection 243–246; everything that still matters was carried forward into the 2026-10-16 §1,
and the struct-stop judgement it points at (2026-10-19 21:00 UTC) has not happened yet.

### §1 as written (2026-10-15) (as of **2026-10-15, ~14:00 UTC — data collection 243**)

### 2026-10-15 update — data refresh + struct-stop era past n=100 screen (no runtime change)

- **Snapshot refreshed.** `handoff_check.py --update` brought the machine-checked block current to 2026-10-15 11:59 UTC (data collection 243, 606 closed, no open trade). Integrity still **0 fail / 8 warn**.
- **Struct-stop era now n=109** (entries ≥ 2026-10-06 03:00 UTC). Crossed the pre-registered n≥100 screen. Outcomes: **34W / 52L / 22BE / 1TIME**; decisive WR **39.5%**; gross **−$30.23 (−$0.277/trade)**; at assumed $0.40 RT **−$0.119R/trade** (from `win_rate_report.py --spread 0.40`). Guard still **PASS** (0 stops inside level; level-bound share 82.6%, median clearance +0.50 ATR, median risk 3.23 ATR).
- **Against the pre-registered bars** (from `ANALYSIS-2026-10-05-stop-loss-geometry.md` §7, unchanged): SL events **5.2 / calendar day** (bar ≤6.5 ✔); SL share **47.7%** (bar ≤47% — still marginal ✗ by 0.7 pp); BE share **20.2%** (≤35% ✔); avg SL loss **$5.91** vs pre-change ~$3.91 = **1.51×** (revert >2.2× ✔); peak-to-trough DD in era **$76.84** (revert >$250 ✔). Gross expectancy still negative. **Not yet a PASS/FAIL judgement** — the scheduled 10-19 21:00 review (targeting n≈130) comes next; this is the first look past the screen.
- **Quote logger is collecting.** `xm_data/` has quotes-2026-10-13..15.csv + symbol_spec. Median spread **$0.55** (p95 $0.58) per oz. Report currently notes STALE (newest row ~2h old at check time — normal if market closed or logger paused). Cost model is moving from pure assumption toward measurement; full 14-day (incl. weekends) still needed before replacing the $0.20/side constant.
- **No open trade.** Last closed #607 BUY SL −$5.91. Equity (true) **$150.96** (engine ledger $167.93, drift +$16.97). Net-of-assumed-cost ledger **−$591.44**.
- **Still no runtime change.** Struct-stop window remains the only live experiment. Do not stack another change until the 10-19 review judges the bars.

### 2026-10-15 (later) — HANDOFF restored and consolidated (docs only, **no runtime change**)

- **The file had been truncated; it is restored.** The daily doc job rewrote `docs/HANDOFF.md` twice on 10-15:
  `43884e1` (14:06 UTC) wrote the single line `PLACEHOLDER - will replace`, and `072459d` (14:07 UTC) put back
  the front matter + §1 only. **§2–§11 were lost** — the gates, the evidence base, next steps, the verification
  ritual, data gotchas, architecture, the deploy runbook and the **§11 protocol itself** — along with the §1
  history blocks, `Definitions` and the 09-29 feed-outage record. **`handoff_check.py` still said FRESH** (it only
  read the snapshot block), so nothing flagged it. Content recovered from `712d106` (the 10-13 version).
- **The gate now checks structure, not just freshness.** `tools/handoff_check.py` gained `doc_structure()`:
  every `## 1.`–`## 11.` section must exist, placeholder markers are flagged, and every `§N` reference must
  resolve. `--update` **refuses to stamp a truncated file**, and smoke Scenario P covers all three rules.
- **§1 no longer accumulates.** The dated session blocks (10-13 tooling, the 10-05 state, the 09-29 outage,
  the superseded stances) moved to **`docs/HANDOFF-HISTORY.md`** (append-only, newest first); §1 keeps the
  current state and pointers only. That is the whole of the 10-15 shrinkage: 223 lines of §1 were 92% history
  that no session ever pruned. New rule 5 in §11 stops it coming back.
- **Why it matters beyond tidiness:** the file is rewritten by an automated daily job, and an 886-line / 68 KB
  document is more than that job can reliably reproduce — the truncation is a symptom of the size. A smaller
  §1 (and a hard structural gate) is the mitigation.

**Current stance (2026-10-15, later):** still **paper-only**, no runtime change. Stop-loss question answered in
`docs/ANALYSIS-2026-10-15-stop-loss-rate.md`: the replay-vs-live gap is closed (tooling fix), and the next candidate, the 0.25 ATR level test, is **pre-registered on paper** (`docs/PREREG-2026-10-15-level-test-0.25.md`) to be deployed only after the 10-19 review.

**Current stance (2026-10-15):** unchanged and still **paper-only**. Edge is **not confirmed**, and neither the
10-15 data refresh nor this docs pass claims one. The struct-stop era has crossed its pre-registered n≥100
**screen** (n=109, 39.5% decisive WR, gross −$0.277/trade, −$0.119R/trade at the assumed cost) with the
mechanical invariant **PASS**ing and every revert trigger clear, but the SL-share bar is still marginal
(47.7% vs ≤47%) and expectancy is still negative — so the judgement stays exactly where the bar put it:
the scheduled **2026-10-19 21:00 UTC review (targeting n≈130)**, thresholds as written on 10-05.
**No runtime change is stacked on the open window.** The honest one-line summary of the book: 606 closed
trades, 31.2% decisive, engine ledger **$167.93** from a $500 start (true equity $150.96, drift +$16.97),
**−$591.44** at the assumed $0.20/side — i.e. **−$0.576/trade true, −$0.976/trade at the assumed cost**.
The cost model is moving from assumption toward measurement (quote logger collecting, median spread
$0.55/oz; needs 14 days incl. two weekends) — a reason to keep measuring, not to size up.

**Dated session history is in `docs/HANDOFF-HISTORY.md`** (append-only, newest first): the 10-13 tooling
session, the 10-05 state block, the 09-29 feed outage, and the stances as written then. §1 is current-state
only — see §11 rule 5.



- **What this session did.** Branch `arena/3f12a4a6-gold-trading-bot`, **no PR yet** (the owner asked to
  finalise first). Compared gold with `bitcoin-trading-bot`'s improvements and changed **only** `tools/`,
  `deploy/` (one new unit file), `docs/`, `.gitignore`, `README.md`, `archive/PROJECT_LOG.md`. `engine.py`, `trade_filter.py`, `dashboard.py` and every
  parameter, gate and exit: **untouched**; the struct-stop window is undisturbed. Verdict per BTC item (done /
  queued / not for gold, with evidence): `docs/ANALYSIS-2026-10-13-btc-port-assessment.md` §3.
- **The struct-stop cutover is 2026-10-06 03:00 UTC, not 10-05 21:00.** PR #28 merged 10-06 00:31:53 and autosync
  deployed it at 03:00:04. #495–#498 (1W/3L, −$9.90) ran the **old** rule and are **not** in the era, so the era is
  **n = 78**. The guard had been red on this: `check_structural_stop.py` now **PASSES** (A1 stop-inside-level **= 0**;
  min clearance +0.36 ATR, level-bound median +0.50; level-bound share 82.1%; median risk 3.23 ATR — all inside the
  A2/A4/A5 bars; the one level-bound trade under 0.5 ATR, #550, is a duplicated log candle, not an engine fault) and
  it now **proves the deploy boundary from the ledger** (last OLD-rule #498 02:39:09 → first NEW-rule #499 03:33:05).
  Erratum at the top of `docs/ANALYSIS-2026-10-05-stop-loss-geometry.md`; thresholds in its §7 unchanged.
- **Replay-harness fix.** `strategy_lab` took the 20-bar level over 19 prior bars; the engine uses 20 (the lab now
  equals the engine's logged `Dynamic_Floor` on 99.81% of bars, was 85.97%). Funnel recall 99.8/99.7 → **100.0/100.0**;
  quoted replay figures move the way the design argued (stop-inside-level 63.8% → 66.4%; master-era replay
  structstop −0.101R → −0.076R at $0.20/side; "better in 3 of 4 eras" unchanged). No conclusion reverses.
- **This file is now machine-checked.** The snapshot block at the top is recomputed by `tools/handoff_check.py`
  and every autosync digest carries `📝 handoff: fresh|STALE` (advisory). §1 had been **8 days / 82 trades stale**
  (it said 493 closed; the box had 575) and the "daily job" last refreshed it on 09-25 (PR #22).
- **Struct-stop era, first look — DESCRIPTIVE ONLY. n = 78 is below the pre-registered n = 100 screen; this is NOT a
  result, in either direction, and the bar is unchanged.** 25W/37L/15BE/1TIME; decisive WR **40.3%** [29.0–52.7];
  gross **−$0.70** (−$0.009/trade, **+0.007R**); **−$31.90 = −$0.409/trade at the assumed $0.40 round trip**;
  SL events **5.1/calendar day** (bar ≤ 6.5); SL share **47.4%** (bar ≤ 47% — marginal); BE share **19.2%** (≤ 35%);
  avg SL loss $5.57 vs $3.91 on the pre-change 0.75R book = **1.42×** (revert > 2.2×); era drawdown below start
  **$13.77** (revert > $250; peak-to-trough $59.67); trades open across a price-log gap **0** (revert at 2+); longest
  hold 240.1 min (the one TIME exit, #526, in-session). **Moving the four old-rule trades out flatters the era by
  $9.90 (−$10.60 → −$0.70 gross)** — disclosed with before/after numbers in the assessment, F1. Pace is ~10.7
  trades/day, so n = 100 lands ~10-15 and the **10-19 21:00 review comes first at n ≈ 130** (weekends are thin).
- **Latent, not bitten:** the daily-loss breaker counts SLs among the last 30 ledger rows (34 entries under-counted,
  never silently off) — queued for the post-window runtime PR (assessment F3).
- **Built after the first review — all tooling, deployable by autosync with no engine restart:**
  - `win_rate_report.py --spread X`: the net-of-cost view (ties to the snapshot, −$549.51 at $0.40 a round trip).
  - **The GOLD quote + contract-spec logger** — `tools/mt5_quotes.py`, `deploy/mt5quotes.service` (installs as
    `mt5quotes-gold`), `tools/xm_quote_report.py`, `tools/broker_time.py`, `docs/XM-LOGGER.md`. Read-only, privacy
    allow-lists (the repo is public), gold's closures handled (a frozen tick is a `STALE` row, never an outage, and
    never moves the learned server offset). Autosync now commits `xm_data/` and the digest has a `📡 xm logger:`
    line; a ⚠️ is raised only when the *logger* stops (newest row > 15 min old), never because gold is shut.
  - **The large-N path** — `tools/history_to_log.py` (proves the server-time → UTC conversion against the live log's
    MT5 era, **observes** a DST change inside the overlap, refuses rather than guesses), `strategy_lab --bars` /
    `--ratchet`, `docs/ACCELERATE-TESTING.md`. **Calibration, like for like** (the live struct-stop era, same window,
    zero cost): the replay gives **+0.066 R/trade** (n=77), the ledger **+0.007** (n=78) — the replay is ≈ **0.06 R/trade
    more generous than live**: inside the noise at this n (SE ≈ 0.1) but in the direction its caveats predict, so read
    absolute replay P&L as optimistic and trust only differences between rows.
  - Smoke is now **A–T, 315 checks, ~10 s, hermetic**; 62 mutations of the new code were all killed; the autosync
    wiring was exercised in a sandbox (bare origin, stubbed `curl`/`systemctl`): fresh / stale / frozen-feed /
    crashed-report / not-installed / `xm_data`-conflict cases, and — the one that matters for this very deploy — the
    **old `autosync.sh` merging its own new version mid-run finishes cleanly** (git replaces files, the running bash
    keeps the old inode). **Neither the logger nor the dump has run against a real terminal** (none exists in the
    sandbox): the first run on the box is their real validation.
- **Decided by the owner (2026-10-13):** leave `NOTIFY` as is (not ported); the `--spread` view, the logger and the
  large-N path: **build** (done above).
- **On the box, in this order — tooling-only, safe inside the window:** (1) after the merge autosync deploys
  everything (no engine restart: `CORE_CHANGED` stays 0); (2) **install `mt5quotes-gold`** (`docs/XM-LOGGER.md` §3)
  **before Sunday 2026-10-25** — the server clock changes that day and the logger's offset column is the evidence
  for the DST rule, and the cost model is still a guess (−$319.51 gross vs −$549.51 at $0.20/side) until it has
  14 days incl. 2 weekends; (3) one `mt5_history_dump.py --bars 100000 --timeframe M1`, then `history_to_log.py` and
  `strategy_lab --bars` (`docs/ACCELERATE-TESTING.md` §2) — its output shows the proof, and anything under a 90%
  exact-OHLC match is refused.

---

## 2026-10-05 (2nd session) — §1 state as it stood then (numbers are as of 10-05)

- Repo: `shashidaren/gold-trading-bot`, default branch `main`. The 10-05 second session (branch
  `arena/bf9e984a-gold-trading-bot`, PR #28) **shipped one runtime change**: the
  **structural stop** (`SL_CLEAR_ATR`/`RR_TARGET` in `engine.py`, §4) plus the
  costed/stateful replay harness that was the stated blocker for judging exit
  changes (`tools/strategy_lab.py`) and a geometry guard (`tools/check_structural_stop.py`).
  Everything else — entries, gates, ratchet trigger, max-hold, lot, mode — is untouched.
  Read `docs/ANALYSIS-2026-10-05-stop-loss-geometry.md` (evidence + the pre-registered bar)
  and `docs/REVIEW-2026-10-05.md` (earlier verdict) before proposing anything else.
- Historical deploys unchanged: **PR #15 MERGED** (09-21, `MAX_HOLD_MINUTES =
  240` live ~06:00); **PR #9** (09-15) BE 0.30→0.75R; **PR #7** (09-10) ratchet
  + BUY-only London blackout + trend-side daily breaker. Production-host
  hardening/verification still **not performed** (§6 item 0).
- Current ledger (**data collection 226**, last bar 2026-10-13 11:59 UTC; **not frozen**, §1a):
  **575 closed / 1 active** (SELL #577 since 10:30, SL 4189.49 / TP 4172.28, ratchet not armed — verified not
  stuck), 110W / 248L / 215BE / **2 TIME** → **30.7% decisive** [26.2–35.7], paper P&L from $500
  **−$319.51 → $180.49** (engine ledger $197.46, drift +$16.97), **−0.136R/trade** (avg 1R $4.08), payoff 1.54,
  scratch rate 37.4%. **At the assumed $0.20/side the same ledger is −$549.51 (−$0.956/trade, −0.253R)** — scratches
  pay a spread the paper engine never books. Integrity **0 fail / 8 warn**; synthetic smoke **A–T passed** (315 checks).
  The 10-05 figures this replaces: 493 closed, 28.8% decisive, −$308.91 → $208.05, −0.163R.
  - **0.75R master book** (entries ≥09-15 06:00; **now includes the struct-stop era**): **n=400**,
    92W/189L/117BE/2TIME, **32.7% decisive** [27.5–38.4], **−$195.31 = −$0.488/trade**; the part *before* the
    deploy (n=322): 67W/152L/102BE/1TIME, 30.6% [24.9–37.0], −$0.604/trade = −0.162R, 8.0 SL/trading day.
    The original −$0.40 falsification bar remains tripped (formally since 09-17).
  - **Max-hold era** (entries ≥09-21 06:00, re-reviewed 10-05, isolation closed): **n=305**,
    72W/148L/83BE/**2TIME**, **32.7% decisive** [26.9–39.2], **−$154.70 = −$0.507/trade**. The 240-min cap bound in-session
    exactly once, **#526** (10-08 BUY, ratchet armed, closed at the cap after 240.1 min, +$0.48); the other TIME exit is
    the **weekend-gap hold #476** (49.1 h, −$1.52) — the cap cannot fire while the market is closed, so positions can ride a
    daily/weekly closure with an unenforceable stop (LIVE risk).
  - 0.30R era unchanged: n=130, 10W/22L/98BE, 31.2% decisive, −$0.321/trade.
    Pre-ratchet: n=45, 17.8%, −$1.834/trade. 0.75R pre-maxhold: n=95, 32.8%,
    −$0.427/trade.
- **Fallback step-2 (ratchet-off) is now ANSWERABLE and the answer is no.** The trigger was met
  (n=209 → now n=223, −$0.646/trade ≤ −$0.40) and the blocker was the missing
  costed/stateful/era-matched harness — that harness exists now (`tools/strategy_lab.py`, funnel
  recall 99.7–100% per era). Its verdict: ratchet-off gross is ≈ breakeven (−0.052R), it works
  only by deleting the scratch bucket (**61.7% of trades become full stop-outs** vs 45.4% today),
  and **stacked on the shipped structural stop it adds nothing (−0.131R vs −0.124R)**.
  **Recommendation: drop step 2 rather than spend an isolation slot on it** (owner may override;
  never back to 0.30R). See `docs/ANALYSIS-2026-10-05-stop-loss-geometry.md` §8(e).
- **`H-side-awareness` DROPPED (10-05, its own bar):** (a) 27 decisive in the
  60-min counter-trend bucket ≥25 ✔; **(b) FAIL** — 60-min aligned BUY better
  (+8.1 pp) but aligned SELL worse (−6.4 pp), and the failing side flips at
  240 min; **(c) FAIL** — no rising-gold sub-period supplies the comparison.
  No BUY ban / SELL-only / momentum gate. BUY-side bleed is observation only:
  max-hold BUY n=92, 24.6% decisive, −$1.306/trade vs SELL 35.7%, +$0.008,
  Fisher p=0.2031 (**weaker** than the 10-01 p=0.1137).
- **Session-band candidate DOWNGRADED (10-05, second session).** It was measured costed and
  cascade-aware for the first time: baseline replay Asia/rollover +0.022R vs London/NY −0.246R
  (gap 0.268R) — but under the structural stop the same split is +0.001R vs −0.084R (**gap
  0.085R**). The band was mostly a **proxy for the stop-geometry defect** (wider LDN/NY tape puts
  a 2·ATR stop inside the level more often), so it fails REVIEW-2026-10-05 §5a's own
  independence clause (b) and must NOT be stacked on the current window. The older
  ledger-only figures (39.8% vs 25.4% dec, pooled Fisher p=0.034) stand as description, not as
  a tradeable gate.
- **Ledger description, unchanged by today:** the master-era bleed is still
  Asia/rollover-better (125 trades 39.8% dec, +$0.258/trade) than London/NY (179, 25.4%,
  −$1.073) and BUY (24.5% dec all-time, −$0.995/trade) worse than SELL (33.3%, −$0.265).
- Candidate refresh done era-correct **and risk-normalized** (R = Profit ÷
  2·ATR): **RSI≥45 still dropped** (−0.151R keep vs −0.135R skip master);
  **MAX_ATR 4.50→2.50 normalized-rejected** (−0.146R vs −0.143R — the dollar
  gap was position risk; ATR≥2.0 actually beats ATR<2.0 in R); **ATR<2.0
  rejected**; **post-BE <5-min same-side re-entry** is the strongest queued
  candidate (−0.325R vs −0.104R master; −0.389R vs −0.111R max-hold) but stays
  observational pending the stateful cascade replay + a pre-registered bar.
- **ANALYSIS-2026-10-01 §4 tool corrections — now mostly covered by
  `tools/strategy_lab.py`, which is the canonical replay for exit/gate decisions:** cost model
  on every exit including BE ✓, SL-streak + wall-clock cascade with production semantics ✓
  (block only while the *last closed trade* was an SL; escalation at streak ≥ 2; daily breaker
  counted by `Exit_Time`), direction-aware blackouts + era-correct gates ✓, era labelling ✓,
  per-era funnel recall as a self-check ✓. **Still open:** MFE/MAE alignment + era labels in
  `analyze_losers.py`; decisive-WR labels + current-rule fallbacks in `pathwalk_sims.py` /
  `phantom_trades.py`; `validate_gates.py` still replays gates ledger-side (cascade-ignorant).
  Those tools remain descriptive only — their simulated profit must not pick a change.
- Live bot historically runs from `/opt/gold` via systemd (`goldbot`, `mt5feed`,
  Wine `mt5`); daily HANDOFF job + autosync every 3 h (§10). Live-host state
  cannot be inferred from this checkout alone.

---

## 2026-09-29 — 🛑 feed outage: 6 h of silent starvation (was §1a)

- **What happened:** the host rebooted at **08:29:15 UTC** (journal
  `-- Boot c22469d0… --`). `goldbot`, `mt5feed` and `mt5` all restarted at
  08:29:18, but **`mt5.service` never came back — stuck in
  `deactivating (stop-sigterm)`**, so the terminal published no more bars.
  `mt5_last_candle.json` froze at `ts=1790681280` (11:28 server / 08:28 UTC,
  mtime 08:29) and `status.json` froze at 08:29:19 → dashboard **STALE** from
  ~08:34 (the only detector that worked).
- **Why it was invisible:** the engine stayed `active (running)` and looped on
  the *deduped* candle, whose `continue` jumped over the stale-feed guard, and
  `feed_stale_seconds()` reads `_last_price_mono` — never set after a restart —
  so it reported `0.0` ("fresh") the whole time. No journal line, no Telegram
  alert; the 09:00/12:00/15:00 autosync digests said `data: no new data` and
  `check_data.py` was 0 fail.
- **Precursor (undocumented):** a second stall **09-28 17:50:05 → 09-29
  03:33:37** (9.7 h, ~283 open-market minutes) with the same signature — so the
  failure hit twice in 24 h, and the ~09-28 "slide" discussion never noticed it.
- **Impact (historical):** ~6 h of London/NY missing (engine does **not**
  backfill) + ~283 open minutes on 09-28. **No trade was open across either
  outage** (#397 exit 09-28 17:40:02, #403 exit 09-29 07:51:03) → no phantom P&L.
  At the outage the ledger froze at 402 closed, 64W/166L/172BE, −$254.99.
  **Recovery now visible in CSVs:** 09-29 14:47:39 (6 h 18 min gap); another
  14:50:40→15:43:06 gap also overlaps no trade. Data advances through 10-01
  14:59:04; §1 has current numbers. This does not prove server-side hardening.
  **Strategy/params untouched; the max-hold isolation window is undisturbed.**
- **Fix shipped (detection only, `docs/REVIEW-2026-09-29-feed-outage.md`):**
  engine feed-health check (`feed_publisher_age_seconds()` = sidecar heartbeat,
  missing/corrupt file, price-event stall — evaluated **before** the dedup,
  journal print every 5 min, Telegram on the 30-min cooldown, one recovery
  line); smoke **Scenario L**; autosync digest now carries
  `📈 candles: ok|STALE N open min`.
- **Ops follow-ups (server-side, not in the repo):** harden `mt5.service`
  (`Restart=always`, `RestartSec=10`, `TimeoutStopSec=30`,
  `KillMode=control-group`, `systemctl enable`), use the recovery runbook in
  §7 of the review, and treat the Wine MT5 terminal as the least reliable
  component (the 08:29 reboot cause is still unexplained).

---

## Stances as written then (superseded, kept verbatim)

**Current stance (2026-10-13):** unchanged and still **paper-only**. Edge is **not confirmed** and nothing in the
10-13 session claims one — it fixed the guard, not the strategy. The struct-stop era is at n=78 with its mechanical
invariant **passing**; the pre-registered read is at n≥100 / **2026-10-19 21:00 UTC**, with the thresholds exactly as
written on 10-05. The honest one-line summary of the book: gross **−0.136R/trade** over 575 trades, **−0.253R at the
assumed cost**, with the new stop's era sitting near gross break-even on 78 trades — which is a reason to keep
measuring (and to measure the cost for real), not a reason to size up.

**Prior stance (2026-10-05, end of day):** Edge is **not confirmed** — and today's
change does not claim one. The pre-change book (0.75R master −$0.581/trade, max-hold
−$0.646) still loses before realistic costs, and the costed replay of the new geometry is
still negative (−0.106R at $0.30 round trip); it halves the bleed and removes a mechanical
defect (a stop that sat inside the level the entry was anchored to), which is why it shipped.
**First real measurement is a pre-registered forward read at n≥100 (~2026-10-19), never
before** — bar and revert triggers in `docs/ANALYSIS-2026-10-05-stop-loss-geometry.md` §7.
The **10-05 re-review is complete**
(`docs/REVIEW-2026-10-05.md`): isolation closed at n=209, the max-hold cap
never bound an in-session trade, and the fallback **step-2 trigger is met** —
so a **ratchet-off experiment is eligible but not approved**: it needs the
costed/stateful harness and an explicit pre-registration + sign-off first.
`H-side-awareness` is **dropped** on its own terms. New candidate (not
adopted): the London/NY session-band bleed. **No runtime change was made or
adopted at the 10-05 *scheduled review* (that review changed nothing).** The structural
stop is the first runtime change since 09-21 and it is a **reversible experiment**: one
commit, `git revert` if the bar fails. Stay paper-only and do **not** treat the bot as
income. Capital decisions remain evidence-gated, not promised by the existing
calendar timeline (§11).


### 2026-10-19 — superseded dashboard-session snapshot

## 1. Where things stand (as of **2026-10-19 — data collection 279**)

**Current stance (2026-10-19, ~06:00 UTC):** paper-only; `engine.py` remains `TRADING_MODE = "FORWARD_TEST"`.

**The book:** **624 closed trades** (122W/271L/229BE/2TIME; 31.0% decisive), engine ledger **$150.69**,
true equity $133.71, net **−$615.89** at the assumed $0.40 round trip. The quote logger has **5/14
complete days, 1/2 weekends** collected (first-look median spread $0.55) — **not enough to replace the
$0.40 assumption**, which therefore stands.

**The only open experiment** is the un-stacked **structural stop** (entries ≥ **2026-10-06 03:00 UTC**),
now **n=127 closed** (37W/60L/29BE/1TIME) over 10 entry dates. Its mechanical guard is green
(`check_structural_stop.py` **PASS** — **0 stops inside their level**, median clearance +0.50 ATR;
replay recall 100.0/100.0), but the pre-registered **screen is NOT met**: **SL share 47.24% against the
strict ≤47.0% bar**; the other four screen measures pass (SL/day 6.00 ≤ 6.5, scratch 22.83% ≤ 35%,
R/trade −0.065R ≥ −0.10R, decisive WR 38.14% [29.1–48.1] ≥ 36%). A PASS is unreachable at n=127
(Wilson LB 29.1% < the required 32.1%), and the era is negative after costs (−$98.30, −0.135R at $0.40).



---

## Replaced §1 — 2026-10-27 (collection 359)

## 1. Where things stand (as of **2026-10-27 — data collection 359; bar log through 11:59 UTC; G1 SIGNED → `structstop1.5` registered, A2 deploy pending**)

**Stance:** paper-only. `TRADING_MODE = "FORWARD_TEST"` and no real order is possible without two independent gates (`docs/EXECUTION-PLAN.md`, “What the phrase means”). Stop geometry is still **`SL_CLEAR_ATR = 0.5`** — registered on 2026-10-27, **not yet deployed**; `RR_TARGET = 1.5`, `BE_TRIGGER_R = 0.75`, `MAX_HOLD_MINUTES = 240`, the 30-min entries-only closure guard (`71317da`) and the 10-26 LIVE-path hardening are frozen — one variable per window. The **DST gate is MET**: the broker offset moved `+3h → +2h` at `2026-10-25 22:00:30 UTC` and the EU rule fits 100% of 27 140 observed rows.

**The book:** **722 closed** (143W/315L/261BE/3TIME; **31.2%** decisive [27.1–35.6]), engine ledger **$92.38**, true equity **$75.44**, net **−$713.36** at the registered $0.40 round trip. Log 52 594 bars to `2026-10-27 11:59:06 UTC`; `check_data.py` 0 fail/8 warn; `handoff_check.py` FRESH (2 advisory).

**Open experiment:** struct-stop era **n=225** (58W/104L/61BE/2TIME), decisive **35.8% [28.8–43.4]**, gross **−0.081R/trade**, SL/day 6.12, SL share 46.2%, avg SL $5.80, era DD $151.65; geometry guard **PASS** (0 stops inside the level, 82.2% level-bound, +0.50 ATR clearance, 3.31 ATR median risk). The **10-19 judgement is closed** (SCREEN MET at n=139, n=150 PASS arm lapsed with its time gate) — the numbers above are grown-sample observations, never a re-judgement. **No demonstrated edge after cost.**

**G1 is SIGNED (2026-10-27, branch A) — `structstop1.5` is the registered window, and A2 (the deploy) is the next step:** the §7 closure-gap REVERT trigger had fired (3 rides vs threshold 2, 0 gap-through, 0 worse exits, 0 weekend rides) and its literal response was a revert to `2·ATR / 3·ATR`. The owner chose the pack's option **(A)** instead — one further structural step, `SL_CLEAR_ATR 0.5 → 1.5` — so `docs/PREREG-2026-10-26-structstop1.5.md` is now the binding bar for one window (**registered, not deployed**; its §3–§7 numbers are unchanged from the draft and may not be edited after outcomes are seen). Nothing about the outcome got easier by being signed: the registered eligibility bar is **3/4** (trade count −21.6%), refreshed costed replay puts `1.5` at **−0.046R/t** at $0.20/side vs live **−0.141** and revert **−0.155**, and PASS needs ≈**48%** decisive WR at n=150 against an era reading of 35.8% — so **KEEP-with-no-edge or REVERT are the likely readings**, which is fine: this is a stop-hunt defect fix, not a claim of edge. Decision record + A1 evidence: `docs/REVIEW-2026-10-27-g1-decision.md`; the question as asked: `docs/BRIEF-2026-10-27-g1-owner-decision.md`.

**Verified 2026-10-27 — the last pre-deploy evidence item that did not need a signature is done:** the first post-DST **daily** break in the price log is `2026-10-26 20:58:09 → 22:00:04 UTC` (61.9 min) and `engine.derive_daily_closure()` returns exactly `(20:58, 22:00)`, so the deployed guard schedule is correct in the new regime and its ±60-min DST adaptation correctly did not fire. It did not need to: the closure is fixed in **UTC**, not broker time — the quote-sidecar freeze window is `20:59 → 22:00 UTC` on 2026-10-22 (`+3h`) **and** on 2026-10-26 (`+2h`). 10-26's reopen had no bar hole; the 10-25 Sunday hole is still open as a **host** item (verify `mt5feed` / `goldbot`; next observation 10-31/11-01).

**Cost and clock:** quote logger **12/14 complete UTC days, 1/2 weekends** (15 files, 38 451 rows, longest outage 706 min on 10-24), median spread **$0.55** and a measured round trip of **$0.55** on 144 matched trades vs the registered $0.40 — $0.40 stays registered until the target is met (`tools/xm_quote_report.py`). Spec `filling_mode = 2` = **IOC only**; account kind **REAL** (a live pilot needs a DEMO account + separate data dir).

**Engine + live gate:** the paper path is stable (`smoke_test.py` A–Z + **AA** + **AB** PASSED, 64 `goldbot` tests, 18 `live_readiness` tests, 16 readiness-tab tests, 154 tests in `tools/` total, `py_compile` OK). `python3 tools/live_readiness.py` = **9 PASS / 8 TODO / 3 MANUAL → LIVE GATE CLOSED**; Track B closes those one check at a time and none of them is permission to trade.

**Pressure:** composite still collinear with side (BUY 85 aligned / 6 mixed, SELL 129 / 5 on the current era) — context, never a signal or a gate. The owner's manual pressure/hold hypothesis remains unmeasured; the private observation-log template is the “Manual observation record” appendix of `docs/EXECUTION-PLAN.md`.

**One-line prompt:** **“Follow execution plan.”** — `docs/EXECUTION-PLAN.md` (“What the phrase means”) states exactly what it authorizes and the two approval gates.

## 1. Where things stand (2026-12-02, collection 648; data through 20:59 UTC)

**Paper only:** `TRADING_MODE = "FORWARD_TEST"`; LIVE gate CLOSED (17 PASS / 0 TODO / 3 MANUAL). No strategy, runtime, cost, or ledger change. `SL_CLEAR_ATR = 0.5`, `CLEAR15_CUTOVER = None` — the structstop1.5 window has **never started**, and its PASS/FAIL date gate (2026-12-01 21:00 UTC) passed without a deploy: nothing was judged, and per PREREG §3 + the 2026-10-20 lapsed-arm precedent a window starting now **cannot PASS**. Before any A2 deployment recheck the owner must record a dated decision — deploy as registered with no reachable PASS, or re-register the re-opened arm at $0.57: `docs/CHECKLIST-2026-12-02-host-actions.md` §1. A local flat status is not host proof. No rebaseline ever; let the paper counter go negative.

**Book:** 1,134 closed (258W/492L/379BE/5TIME), decisive 34.4%, engine $122.30, true equity $105.38, net −$848.22 at $0.40 round trip. Era n=637 (173W/281L/179BE/4TIME), 38.1% decisive [33.8–42.7], gross −0.033R/trade (pressure scale), drawdown $207.87, guard PASS (0 inside level, 81.6% level-bound, +0.50 ATR, 3.10 ATR median risk). Book negative before costs; no demonstrated edge. Estimated runway ≈175 trades / ~13.2 trading days to $0.00 (bootstrap 90% 159–3,162), highly uncertain. Gap rides 10/2 REACHED (1 stop-through #815 −$2.77, 0 worse exits, 0 weekend rides); prior judgement remains closed.

**Feed:** trailing 14-day forensics still reports the same two unresolved BOTH FEEDS DOWN intervals (Nov 26 19:27–20:55, Nov 27 19:42–20:55; 161 open min total, 0 exposed trades). Broker schedule and host logs are still unverified, so the literal B5 no-hole test remains **not clean**. Quote logger: 48/14 complete days + 6/2 weekends (target MET), 96,870 usable rows, median spread $0.55; spec captured 2026-12-02 20:28:56 UTC (REAL, 1:1000, IOC; EU-DST fits 100.00% of rows). #819 remains not judgeable. See `docs/REVIEW-2026-12-02-collection-648-refresh.md`.

**Next:** the dated host/owner checklist is `docs/CHECKLIST-2026-12-02-host-actions.md` — A2 owner decision + flat-host deploy procedure; B5 feed acceptance (resolve the two Nov 26/27 intervals), restart durability and DEMO run in a separate data directory; downstream MANUAL items (`cost_model` via demo fills/broker statement, `edge_evidence` via a completed window); owner-only backlog (A8 manual rule, E2 re-registration candidate, next-window $0.57 registration, G2). No gate has been bypassed; no experiment has started or been judged. $0.40 remains the registered yardstick and $0.57 must be written into any next-window pre-registration before its first trade.
