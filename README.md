# gold-trading-bot

Forward-testing engine for a gold (XAU/USD) price-action strategy. All trades
are simulated (paper) until the strategy proves an edge — and until the LIVE
execution gate is open. For a new session, the owner simply says
**“Follow execution plan.”** (“Execute the plan.” is the older alias). The
phrase's exact authority, the session ritual and the gated two-track queue are
in `docs/EXECUTION-PLAN.md`; current state and operating rules are in
`docs/HANDOFF.md`. The phrase never authorises real orders or a switch to LIVE:
two explicit approval gates remain (pre-registration sign-off and real money).
See `archive/PROJECT_LOG.md` for the full architecture, strategy rules, and
changelog, and `docs/REVIEW-2026-10-26-full-system-audit.md` for the latest
full-system review.

## 📁 Where everything lives

| Path | What it is |
|---|---|
| `docs/EXECUTION-PLAN.md` | **Canonical session queue.** Say **“Follow execution plan.”** (alias “Execute the plan.”): run the ritual, do the lowest-numbered eligible step only, land the result in a dated doc, and never bypass a pre-registration or the two approval gates. Track A = strategy evidence, Track B = LIVE execution engineering, Track C = go/no-go. |
| `docs/REVIEW-2026-10-26-full-system-audit.md` | **Latest full-system review**: current evidence, the LIVE-path gaps, what “finalise the engine” actually requires, and the honest live-readiness verdict. |
| `docs/PREREG-2026-10-26-structstop1.5.md` | **REGISTERED (owner signed G1 on 2026-10-27, branch A)** — the binding one-variable bar for the `structstop1.5` window (`SL_CLEAR_ATR 0.5 → 1.5`), with SCREEN/PASS/REVERT thresholds that may no longer be edited or re-tuned. **Registered ≠ deployed:** `engine.SL_CLEAR_ATR` is still 0.5 and `strategy_lab.CLEAR15_CUTOVER` is `None`, so the window has not started and no pre-change trade counts into it. Decision record: `docs/REVIEW-2026-10-27-g1-decision.md`. |
| `docs/BRIEF-2026-10-27-g1-owner-decision.md` | **G1 decision pack (owner-facing):** the approve / reject / hold question in one page — refreshed costed replay for `0.5 / 1.0 / 1.5 / revert`, what a wider stop actually costs per trade, why a PASS needs ≈48% decisive WR at n=150, the timing slack against the 2026-12-01 date gate, and the signed post-DST daily-break check. It prepares the decision; it does not make it. |
| `tools/live_readiness.py` | Read-only **LIVE gate scorecard**: 20 AST/data/evidence checks, `--json` / `--strict`. A PASS is a code check, not a demo test. Current verdict: **CLOSED**. |
| `readiness.py` | **Owner's readiness timeline in days** behind the dashboard's 🚦 Readiness tab (`?tab=readiness`): elapsed forward-test / era days, days left to the cost sample / DST cross-check / pre-registered window, the conditional 2–4 month edge review and 6–12 month G2 review, a dated **completed** milestone list, the **pending** owner/host blockers and the live 20-check scorecard. Stdlib-only, read-only, never imports the engine, writes no state and cannot open the gate. `python3 readiness.py` / `--json` prints the same view; `?readiness=refresh` forces a fresh read past the 5-minute cache. Tests: `tools/test_readiness_tab.py` (16). |
| `docs/HANDOFF.md` | **Current session handoff** — current state, definitions, evidence, next steps, and ops. Read it with the execution plan. §1 is current-state only. |
| `docs/HANDOFF-HISTORY.md` | Dated session archaeology — the per-session state blocks §1 replaced (append-only, newest first). Read it for the *why* behind a rule or the full record of an incident, **never for current numbers**. |
| `engine.py` | Data ingestion, indicators (EMA/RSI/ATR), the Buy/Sell signal funnel, trade execution. Includes `migrate_trades_csv()` — self-healing schema fix (see 09-10 review) — the **structural stop** (`SL_CLEAR_ATR = 0.5` + `RR_TARGET`, live **2026-10-06 03:00 UTC** — planned for 10-05 21:00, deployed by the 03:00 autosync: risk = `max(2·ATR, |entry − level| + 0.5·ATR)`, TP = 1.5 × that risk — see `docs/ANALYSIS-2026-10-05-stop-loss-geometry.md`), and the breakeven stop ratchet (`BE_TRIGGER_R`: 0.30R since the 09-10 losing-trade analysis, **raised to 0.75R on 09-15** — the tight trigger was scratching 77% of trades; see `docs/REVIEW-2026-09-15.md`). |
| `docs/ANALYSIS-2026-10-05-stop-loss-geometry.md` | **Why the stop-loss rate is high, and the change that shipped for it** (structural stop, live 2026-10-06 03:00 UTC; the doc's own 10-05 21:00 cutover is corrected in its erratum): the inert `FLOOR_BUFFER_PCT` level test, the ~64–66% of trades whose stop sat *inside* the 20-bar level, the costed/stateful era-matched evidence, everything rejected, and the **pre-registered forward bar** (§7) that must be judged at n≥100 before anything else changes. |
| `docs/AUTOSYNC.md` | How the unattended data sync + auto-deploy works, how to read the Telegram digest, and **why the deploy time (not the plan) is the era cutover**. |
| `docs/ANALYSIS-2026-10-13-btc-port-assessment.md` | Which of the `bitcoin-trading-bot` improvements transfer to gold, which were ported, which were rejected and why, and what is queued behind the open struct-stop window. |
| `docs/ANALYSIS-2026-10-16-dashboard-pressure.md` | What the dashboard's market-context layer is, the composite's weights, and the **calibration** that keeps it honest: on the live book the buy/sell gauge is **collinear with side** (no `against` bucket on either side, in either era) — context, never a signal. |
| `docs/XM-LOGGER.md` | The **GOLD quote + contract-spec logger** (`tools/mt5_quotes.py`, `deploy/mt5quotes.service`, `tools/xm_quote_report.py`): service runbook, `xm_data/` schema, closed-market and DST handling, and limits on cost conclusions. |
| `docs/ACCELERATE-TESTING.md` | The **large-N history path**: dump M1 history → `tools/history_to_log.py` (proves the broker-server → UTC conversion against the live log, refuses rather than guesses) → `strategy_lab.py --bars`. How to read it, and why a result there is a hypothesis to pre-register, never a reason to change a rule. |
| `tools/pressure_report.py` | Prints the dashboard's read layer: tape pressure, the engine's gate read, location/risk, portfolio state, the §7 era verdict, feed health and the composite's **calibration** (does it separate outcomes, per side and era?). `--root DIR`, `--era …`, `--json`. Read-only, exits 0. |
| `docs/ANALYSIS-2026-10-19-signal-outlook.md` | **"Given a very strong (8/8) signal, where does price head?"** — measured on the bot's own taken signals: at 15–60 min the direction is a coin flip (≈49% [41–57] pooled @30m, live era), the target prints before the stop ~1/3 of decisive races vs the 40% the 1:1.5 geometry needs, and bigger wicks do not follow through better. The deliverable is a cone + base rates, never an arrow. |
| `docs/PROPOSAL-2026-10-23-manual-chart-tab.md` | **Which chart tools are worth putting on a dashboard, and where to place a manual trade.** Ranks the classic gold-trader toolkit against this repo's own measurements: tiers 1–2 ship (candles, boxes, entry/stop/target bands, the **cost ruler**, session shading, prior-day rails, EMA/RSI/ATR read-outs), tier 3 is refused as decoration (Fibonacci, pivots, round numbers — unmeasured; VWAP, volume profile — the feed carries *tick* volume; trendlines, H&S, Elliott — subjective). Includes the placement playbook (`R ≥ 10 × round-trip cost` → a ≥3 ATR stop on this tape) and the **🧭 Chart & Placement** tab (§3). |
| `tools/test_manual_chart.py` | 35 hermetic tests for `chart.py`: aggregation never invents a bar, the forming candle is flagged, pixel geometry stays inside its plot, shared box edges are merged not double-labelled, an off-range level is pinned rather than dropped, the cost ruler matches the $0.40/$0.55 models, the box chooser refuses a 70-ATR prior-day box, and a card is never `ready` on a sub-1R target or a >10%-of-R spread. |
| `docs/ANALYSIS-2026-10-20-box-theory-manual-trading.md` | **"Can I use box theory for manual gold trades?"** — measured on the repo's own tape: box breakouts and fades land **on or below the driftless reference** at both box sizes (20-bar: 56.8% vs 55.1% ref; 60-bar: 55.3% vs 53.0%), 74–75% of breaks close back inside within 15 min, and the only near-break-even geometry is the stop placed **outside the whole box**. Verdict: boxes are a place to put a **stop**, not a place to read a prediction. Includes the working manual rules, the bar to beat, and the dashboard **📦 Boxes & Timing** tab (§6). |
| `tools/signal_outlook.py` | That estimate, printable any time: forward walks after every taken signal (per side/era, Wilson CIs, MFE/MAE, barrier race vs the 40% driftless reference, trend-anywhere baseline) + the cone applied to the last bar when a side is 8/8. `--root DIR`, `--era structstop|075|all`, `--spread …`, `--json`. Read-only, exits 0. Core in `pressure.py` (`signal_outlook`/`outlook_now`); dashboard renders it as the 🧭 panel. |
| `tools/strategy_lab.py` | Canonical **costed, stateful, era-matched** full-strategy replay (funnel + exits + cooldown/breaker/blackouts). Read-only. This is what an exit or gate idea must be measured with; `exit_sims.py` / `pathwalk_sims.py` / `phantom_trades.py` predate it and are cascade-ignorant. `--bars FILE` replays today's rules over converted broker history (large-N mode; `docs/ACCELERATE-TESTING.md`). |
| `tools/box_report.py` | Live boxes (the engine's own 20-bar level, last 1h / 4h, prior trading day) with distance to each edge in $ and ATR, the structural stop/TP each edge implies, and cost as a share of risk — then the measured verdict: four breakout/fade geometries, target-first share vs the no-edge reference, Wilson CIs, sequential one-position sampling, censored at gaps/end. `--alert-scan` adds the chop/retest read and replays how many Telegram notices the current rule would have sent. `--root DIR`, `--spread $`, `--json`. Read-only, stdlib + `pressure`, exits 0. Tests: `tools/test_box_report.py`. |
| `docs/ANALYSIS-2026-10-21-box-chop-retest-alerts.md` | **"Is the market choppy, what is the last break doing, and when should the box watch say something?"** Adds the measured chop read (14/18 breaks in the last 24 h closed back inside = **78%** vs a **74%** baseline — normal chop, but efficiency 0.04 and a 3.0-vs-4.7 ATR compressed box), retest tracking on a box frozen at the break (94% retested within 30 bars, median 3; entering the held retest = **59.0% vs 57.2% ref**, no edge), and the optional Telegram notifier (**5.1 messages/day** measured). Includes the negative results: a 10 pp "chop filter" found on overlapping events **vanished and partly reversed** under the one-position convention. |
| `tools/box_alert.py` | **Optional, display-only** Telegram notifier: sends one rate-limited message when a box edge breaks with every condition green (fresh close beyond, feed/session/risk/volatility pass, spread ≤ 10% of R, no chase). The decision lives in `pressure.box_alert()`, so the sidecar, the dashboard preview and the `--alert-scan` replay share one implementation. Places no order, imports no engine module, writes only its own state (dedupe + the `--loop` heartbeat). Reads the Telegram pair and its `GOLD_BOX_ALERT*` knobs from the environment, then `/opt/gold/.env`. `--quiet` (the autosync `🔔` line) says whether it is configured **and running**. `--once/--loop/--dry-run/--test/--quiet/--json/--env-file`. Unit: `deploy/boxalert.service`. Tests: `tools/test_box_alert.py` (34). |
| `trade_filter.py` | Risk gatekeeper: direction-aware session blackouts (London blocks BUYs, allows SELLs), SL cooldowns, momentum-gated daily-loss breaker (trend-side-only after limit), ATR bounds. |
| `dashboard.py` | Flask bot dashboard: **Simple**, **Journal**, **📦 Boxes & Timing**, **🧭 Chart & Placement** (`?tab=chart`, `?tf=1|5|15`), **🤝 Manual Trade** (`?tab=manual` — sizing, stop geometry, cost ruler, daily-break clock, private journal), **🧾 Manual desk** (`?tab=desk` — conditions, cost/break-even, private §7 template; the bot's open paper trade is drawn on the chart), **🚦 Readiness** (`?tab=readiness`) and **Full**. Display-only; it never drives trading. |
| `goldbot/` | **The v2 harness** — a modular, pure-stdlib redesign built on the v1 post-mortem: higher timeframes so the round trip is ~2% of risk instead of ~19%, an explicit cost floor that *refuses* a trade whose risk cannot carry it, and a replay that reports every number against the costed break-even. It places no orders and never imports the v1 engine. `python3 -m goldbot --compare`. See `docs/REDESIGN-2026-10-23-v2-harness.md`. |
| `pressure.py` | The read-only module behind those panels (stdlib only, no engine import — `tools/smoke_test.py` Scenario U pins its mirrored thresholds to `engine.py`/`trade_filter.py` and asserts it writes nothing). |
| `manual_desk.py` | **Display-only Manual desk read layer** for the owner's *own* manual trading (2026-11-26): the bot's open paper position, an 8-row conditions checklist read back from the engine's gates, cost / break-even arithmetic with **$0.40 pinned as binding**, a cost ruler and the private §7 observation template. Stdlib only, no engine import, no writes; the verdict is conditions only and **never** a buy/sell signal or a bot gate. `python3 tools/manual_desk_report.py` / `--json` / `--template` prints the same brief; `tools/test_manual_desk.py` (29). |
| `docs/ANALYSIS-2026-11-26-manual-desk.md` | **Dated session record**: ritual refresh on collection 598, B5's trailing-14-day feed precondition MET on checked-in data (not host proof), step selection under §6, and the Manual desk scope decisions. No strategy variable, cost, ledger row or gate changed. |
| `manual_plan.py` | **Display-only Manual Trade read layer** (main PR #72): the structural stop on the trader's own entry, cost as a share of 1R with break-even decisive WR, a broker-grid lot table snapped down, the observed daily-break clock, and a private host-local §7 journal. Stdlib only, no engine import, no bot-file writes; `python3 tools/manual_trade.py` / `tools/test_manual_plan.py` (39). |
| `docs/MANUAL-TRADING.md` / `docs/ANALYSIS-2026-11-26-manual-trading-aids.md` | Main's operator playbook and dated analysis for the 🤝 Manual Trade tab. Complementary to the 🧾 Manual desk; both are display-only and neither places an order. |
| `trades.csv` | **The ledger** — one row per closed trade (16-field schema with `Trade_Type`). |
| `forward_test_log.csv` | 1-minute candle log with all indicator values per bar. |
| `skipped_trades.csv` | Every full signal the risk layer blocked, with reason. |
| `status.json` | Live engine state (equity, funnel counters, daily losses). |
| `archive/PROJECT_LOG.md` | Living changelog, architecture notes, longer history. |
| `docs/REVIEW-*.md` | Per-cycle data reviews (REVIEW-2026-09-09, REVIEW-2026-09-10, ...). |
| `archive/` | Historical backups, old engine versions, pre-fix data copies. |

## 🧰 Tools (run in this order on every new data drop)

```bash
python3 tools/check_data.py       # 1. integrity gate — run FIRST, trust nothing before it passes
python3 tools/live_readiness.py   # 1b. LIVE execution gate scorecard (read-only; --strict exits 1 while CLOSED)
python3 tools/test_live_readiness.py # 1c. LIVE-path hermetic tests
python3 tools/test_live_manage.py    # 1c2. LIVE broker-side BE ratchet / time-stop tests (fake MT5)
python3 tools/test_live_safety.py    # 1c3. LIVE pre-order guards: connection, broker sizing, cost-as-%-of-R
python3 readiness.py              # 1d. readiness timeline in days: done vs pending (--json; dashboard ?tab=readiness)
python3 tools/test_readiness_tab.py # 1e. Readiness tab hermetic tests
python3 tools/feed_forensics.py --days 14 # 1f. §6 feed acceptance test (B5 data precondition)
python3 tools/manual_trade.py       # 1g. main's display-only manual-trade read
python3 tools/test_manual_plan.py   # 1h. Manual Trade hermetic tests (39)
python3 tools/manual_desk_report.py # 1i. display-only manual-trading brief (--template = private §7 header)
python3 tools/test_manual_desk.py  # 1j. Manual desk hermetic tests (29)
python3 tools/win_rate_report.py  # 2. win-rate decomposition (era/side/day, ratchet grid)
python3 tools/validate_gates.py   # 3. replay entry gates against all historical trades
python3 tools/phantom_trades.py   # 4. what did the blocked (skipped) signals actually do?
python3 tools/pathwalk_sims.py    # 5. sequence-aware exit-rule replay (honest exit test)
python3 tools/analyze_losers.py   # 6. winner/loser features + entry-filter experiments
python3 tools/exit_sims.py        # 7. quick MFE exit scan (overstates — confirm via 5)
python3 tools/smoke_test.py       # 8. engine regression tests (gates, SELL, drift auto-fix)
python3 -m unittest discover -s goldbot/tests -t .   # 8b. v2 harness tests (stdlib, no deps)
python3 -m goldbot --compare      # 8c. v2: is the timeframe thesis real? (read-only)
python3 tools/momentum_regime.py  # 9. falling-gold / side regime + the 09-28 registered bar
python3 tools/strategy_lab.py --calib-only  # 10. CANONICAL replay (costed, stateful, era-matched) —
                                            #     required before any exit/gate/param idea is judged
python3 tools/strategy_lab.py --table --only baseline,structstop  # 11. era x cost counterfactual grid
python3 tools/check_structural_stop.py      # 12. is the stop really beyond the tested level? (2026-10-05 rule;
                                            #     also proves WHEN the deploy happened from the ledger itself)
python3 tools/handoff_check.py              # 13. is docs/HANDOFF.md still telling the truth? (--update refreshes the block)
python3 tools/signal_outlook.py --root .    # 13c. where did full (8/8) signals head? cone + base rates per side/era
                                            #     (display-only; docs/ANALYSIS-2026-10-19-signal-outlook.md)
python3 tools/box_report.py                # 13d. box theory: live 1h/4h/day boxes + measured breakout/fade edge
                                            #     (read-only; docs/ANALYSIS-2026-10-20-box-theory-manual-trading.md)
python3 tools/box_report.py --alert-scan   # 13e. + is the tape choppy? what is the last break doing?
                                            #     + how many Telegram notices would the rule have sent
python3 tools/box_alert.py --once --dry-run # 13f. the box-watch Telegram notice, without sending it
python3 tools/pressure_report.py            # 13b. dashboard read layer: tape pressure, gate read, §7 era verdict,
                                            #     and the calibration of the pressure gauge (display-only)
python3 tools/win_rate_report.py --spread 0.40   # 14. the same report net of the assumed round-trip cost (default output unchanged)
python3 tools/xm_quote_report.py            # 15. what the quote logger measured: spreads, cost vs the assumed $0.40, server clock, spec
python3 tools/cost_model.py                 # 15b. the ALL-IN cost model: spread (measured) + swap (computed) +
                                            #      slippage/commission (declared unobservable, with sensitivities)
python3 tools/feed_forensics.py             # 15c. which feed lost data and whether a position was open: closure vs
                                            #      outage vs logger fault, minute by minute, using the other feed as the witness
python3 tools/history_to_log.py mt5_history.csv --out history_utc.csv && python3 tools/strategy_lab.py --bars history_utc.csv
                                            # 16. large-N: broker history -> validated UTC -> replay (docs/ACCELERATE-TESTING.md)
```

All tools are read-only except the engine's own self-healing migration. Every
tool that re-walks 1-min bars must key BE geometry on the logged *shape*
(`Stop_Loss == Entry_Price` appears on scratches AND on winners that armed the
ratchet before TP printed), recover the pre-ratchet risk from the **reward leg**
(`|TP − Entry| / 1.5`) rather than from `2·ATR` — from 2026-10-05 the stop is
*structural* (it clears the 20-bar level) so the ATR multiple is only a floor —
and must treat a SELL's favourable bar extreme as its LOW — both of those were
wrong until 2026-09-15. `tools/exit_sims.py`, `pathwalk_sims.py`
and `phantom_trades.py` are **cascade-ignorant** (no
one-position/cooldown/breaker state, no costs): descriptive only. Use
`tools/strategy_lab.py` for anything that would change a rule.

## 🚀 Deploying to production

Production files live at `/opt/gold/` (paths hardcoded in `engine.py` /
`trade_filter.py`). Normal deploy is **unattended**: merge to `main` → next
`tools/autosync.sh` cron cycle (every 3h) pulls, smoke-tests on code changes,
and restarts the engine only if `engine.py` / `trade_filter.py` changed.
See `docs/HANDOFF.md` §10 and `docs/AUTOSYNC.md`. Manual path: `git pull` on the server + restart the
engine. On restart the engine auto-migrates `trades.csv` if needed (keeps a
`.bak-pre-migration` backup) and resyncs `status.json`.

## 📡 Forward-test data source

Default is the **Twelve Data WebSocket** (`TWELVE_DATA_API_KEY`). The free plan's
WebSocket access is a *trial* allotment — when it expires the endpoint accepts
the handshake and immediately closes the connection, so the log silently stops.
Check the plan/WS status at [api.twelvedata.com](https://api.twelvedata.com) if
`forward_test_log.csv` stops growing.

Alternative: `DATA_SOURCE=MT5` in `.env` sources closed M1 GOLD candles from the
local Wine MT5 terminal (broker feed, no plan limits). Architecture: the Linux
engine never imports `MetaTrader5` (the package has no Linux wheels) — instead a
small sidecar `tools/mt5_feed.py` runs under the Wine Python in the same prefix
as the terminal (the same pattern as the `mt5-balance` shell alias:
`WINEPREFIX=~/.mt5 xvfb-run wine C:/Python312/python.exe ...`) and publishes the
latest closed candle to `/opt/gold/mt5_last_candle.json`, which the engine reads.
Run the sidecar as a service: `sudo cp deploy/mt5feed.service /etc/systemd/system/
&& sudo systemctl daemon-reload && sudo systemctl enable --now mt5feed`.
Trading stays simulated either way. The engine auto-reconnects stale feeds and
alerts on Telegram (10-min silence threshold, muted during the daily break).

A second, **read-only** sidecar, `tools/mt5_quotes.py` (`deploy/mt5quotes.service`, installed as
`mt5quotes-gold`), logs the XM bid/ask spread every 30 s and the contract spec to `xm_data/`, so the assumed
$0.20/side cost can be measured; it never touches orders or the engine. See `docs/XM-LOGGER.md`.

## 🆕 Starting a new session / handing off to a new agent

1. **`docs/HANDOFF.md` first** — current ledger, definitions, next steps, ops
   (`docs/HANDOFF-HISTORY.md` only if you need the history behind something).
2. Latest `docs/REVIEW-*.md` / `docs/ANALYSIS-*.md` if the handoff points at them
   (current structural-stop decision: `docs/REVIEW-2026-10-19-struct-stop-judgement.md`; its
   binding thresholds remain in `docs/ANALYSIS-2026-10-05-stop-loss-geometry.md` §7. The
   earlier n=127 interim record is `docs/REVIEW-2026-10-19-struct-stop-screen.md`; display-only
   dashboard context and signal-outlook methods are documented in the two 2026-10-19 analysis files).
3. `git log --oneline` — what changed recently.
4. `python3 tools/check_data.py` before drawing conclusions from the CSVs.
5. Answer "does X look like Y?" questions with a dated `docs/ANALYSIS-*.md` (CIs,
   era split, side split) + a registered bar in the handoff — never with an
   ad-hoc parameter change, especially mid-isolation.

Document each review cycle as a new `docs/REVIEW-YYYY-MM-DD.md`, update
`docs/HANDOFF.md` §1/§4–§6, and add a changelog line to `archive/PROJECT_LOG.md`.
**§1 is current-state only** — rewrite it in place and move the block it replaced to
`docs/HANDOFF-HISTORY.md` (HANDOFF §11 rule 5; `handoff_check.py` fails on a truncated or
renamed section).

### Telegram notification policy

Only autosync sends Telegram notifications (including its digest and incident reports).
Engine trade, feed and risk messages, box alerts, watch plans and test messages are
suppressed regardless of `GOLD_TELEGRAM_KINDS` or `GOLD_BOX_ALERTS`. Box dry-run
previews remain available. The change takes effect after autosync successfully deploys
and restarts the engine and any installed box-alert sidecar; until then the old running
processes can still send messages. Check the deploy digest for restart failures.
