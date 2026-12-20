# CHECKLIST 2026-12-02 — host & owner actions (the readiness pending items)

**What this is.** A dated operational checklist for every action the readiness view still lists as pending (`python3 readiness.py` → PENDING/BLOCKED; `python3 tools/live_readiness.py` → **17 PASS / 0 TODO / 3 MANUAL, LIVE gate CLOSED**). Every item here is a host/operator or owner action: **none can be completed from a repository checkout, and nothing in this file grants permission** — it changes no gate, parameter, cost or ledger. Where this file and a dated pre-registration/REVIEW disagree, the pre-registration/REVIEW wins. Never commit host credentials, account identifiers, balances or `.env` values in anything produced from these steps.

**State at writing (collection 648, data through 2026-12-02 20:59 UTC).** Paper only; `TRADING_MODE = FORWARD_TEST`; no open trade locally (**not host evidence**); `SL_CLEAR_ATR = 0.5`; `CLEAR15_CUTOVER = None` — the structstop1.5 window has **never started**. The book is negative before costs (net −$848.22 at the registered $0.40); there is no demonstrated edge. Session record: `docs/REVIEW-2026-12-02-collection-648-refresh.md`.

## 0. Ground rules

- No real orders, no LIVE arming (`GOLD_LIVE_ARMED` stays unset), no kill-switch drills outside a B6 runbook.
- Never hand-edit `/opt/gold`; never raw-pull around `tools/autosync.sh`. An `engine.py` change lands only through the registered autosync merge (engine restart + smoke gating); dashboard-only changes restart the dashboard.
- Never fabricate or backdate evidence (`docs/DEMO-EVIDENCE.md`, broker statements, logs). A gate that cannot be honestly promoted stays closed — that is the system working, not failing.
- A flat local `status.json` is never host evidence; host-flat must be verified **on the host, at deploy time**.
- The lapsed 2026-12-01 date gate judges nothing and starts nothing (§1).

## 1. OWNER DECISION — option B selected 2026-12-06

Facts, all dated:

- `docs/PREREG-2026-10-26-structstop1.5.md` §3: the window is entries with `Entry_Time ≥ <recorded deploy time UTC>`; PASS/FAIL is judged at **n = 150 closed trades or 2026-12-01 21:00 UTC, whichever comes first**. The deploy never happened, so the date gate passed **before the window's first trade**.
- §3 also fixes the precedent: crossing n=150 *after* the date gate does **not** reopen PASS, and the 2026-10-20 record states a lapsed arm "must not be re-judged on the grown sample; a re-opened arm needs a new dated pre-registration." **A window starting now cannot produce a PASS.** The gate passing judged nothing; the arm is simply lapsed.
- `docs/REVIEW-2026-11-22-a6-cost-decision.md`: **$0.40** stays the registered cost for the structstop1.5 window (its §C override fires only above $0.70; measured all-in is $0.57), and **any next-window pre-registration from 2026-12-01 21:00 UTC must specify $0.57 ($0.285/side) before its first trade**.

Decision (owner; record in a dated `docs/REVIEW-YYYY-MM-DD-a2-window-decision.md` **before** any merge):

- [ ] **Option A — deploy A2 as registered**, accepting that the window can only yield geometry (A1–A5), SCREEN (n≥100) and REVERT damage-trigger readings, with **no reachable PASS**; cost basis stays $0.40 per the frozen PREREG. Record why it still serves the owner's intent (G1 was signed for the clearance step, never as a PASS promise).
- [x] **Option B — do not deploy**; re-register the re-opened arm as a **new dated pre-registration** (the mechanism this repo allows), specifying $0.57 per the A6 decision, with its own window, date gates and §2-style freeze.
- [x] Link the decision from `docs/EXECUTION-PLAN.md` §3's A2/A5 rows.

**Decision recorded:** `docs/REVIEW-2026-12-06-a2-window-decision.md`. Do not deploy under the lapsed registration. A new registration and its own gates are required before any deployment.

## 2. Historical A2 procedure — not authorization to deploy

**Option B selected:** the procedure below describes the old lapsed registration, not a current deploy instruction. A new dated registration must first be prepared and approved, and its own procedure and gates must govern. In particular the actual host autosync commit time cannot be known in advance; record the cutover after it occurs, never fabricate it.

Preconditions:

- [ ] Re-read `docs/PREREG-2026-10-26-structstop1.5.md` in full — status line, §2 freeze, §3 window; `git log` the file to confirm it is unedited since the 2026-10-27 sign-off.
- [ ] The §1 owner decision exists, is dated, and names the cost basis.
- [ ] On the production host **at merge time**: no open position in the MT5 terminal (magic-filtered), engine idle. Note the host clock/timezone.

Procedure (one commit, registered autosync path only):

- [ ] `engine.py`: **exactly one line** `SL_CLEAR_ATR = 0.5 → 1.5`. Nothing else — §2 forbids a second variable, re-tuning, or re-slicing.
- [ ] In the same change, set `tools/strategy_lab.py` `CLEAR15_CUTOVER` **and** `pressure.py` `CLEAR15_CUTOVER` to the host's `autosync: merge upstream` commit time (UTC). Until then every clear15 path prints `NOT STARTED` by design.
- [ ] Let autosync handle the engine restart and smoke gating (Scenario AB is the one-dial geometry proof).

Verify and record:

- [ ] `python3 tools/check_structural_stop.py --era clear15` prints the OLD/NEW bracket and the A2 clearance line (it must no longer say `NOT STARTED`).
- [ ] `python3 tools/win_rate_report.py`, `python3 tools/pressure_report.py --root . --era clear15`, `python3 tools/journal.py --era clear15` show a live structstop1.5 era.
- [ ] Write a dated `docs/REVIEW-YYYY-MM-DD-a2-clear15-deploy.md` with the exact cutover timestamp and the outputs above.

After the deploy (not now):

- [ ] A3 interim geometry check at **10–20** new-era trades (A1–A5, before any P&L reading).
- [ ] SCREEN at n≥100; REVERT triggers per PREREG §5 (net ≤ −0.15R at n≥100; era DD > $250; avg SL > 2.2× $5.88; any post-change stop inside its level; 2+ post-change trades open across a daily/weekly closure). No re-slicing, no mid-window re-cost (the override fires only above $0.70).

## 3. B5 — DEMO-account evidence + 48 h stable run (host/operator)

**2026-12-06 update:** collection 676 adds a third unresolved BOTH FEEDS DOWN interval, Dec 4 12:46–13:20 UTC (34 expected-open minutes, no exposed trades). Investigate host/terminal/feed logs around this interval as well as the older holiday intervals; quote logging continued with stale ticks. Cause is not established, and the 14-day test remains not clean. See `docs/REVIEW-2026-12-06-collection-676-refresh.md`.

**Precondition 1 — feed acceptance (currently NOT clean):**

- [ ] Obtain the broker's **published schedule** for 2026-11-26/27 (US-Thanksgiving early close) plus host/feed logs covering ~19:25–21:00 UTC on both days; confirm or refute that the two unresolved `BOTH FEEDS DOWN` intervals (2026-11-26 19:27→20:55, 88 open min; 2026-11-27 19:42→20:55, 73 open min; **0 exposed trades**) were holiday closures, not outages. Record the resolution in a dated note — do not silently exempt them.
- [ ] Fix **host restart durability** first (the November 3-in-6-days outages are historical, but a 48 h run needs a feed that survives 48 h).
- [ ] At demo start, `python3 tools/feed_forensics.py --days 14` on fresh data shows **no `BOTH FEEDS DOWN` row**.

**Precondition 2 — demo setup:**

- [ ] A separate **DEMO** account (the captured spec says REAL — the demo run must not point at that spec/account) and a **separate data directory**.
- [ ] The LIVE path against the demo broker; strategy otherwise unchanged (`SL_CLEAR_ATR = 0.5` unless §2 has landed — and if it has, the §1 decision governs what window this evidence serves). No second variable.

**The 48 h run must cover, and the evidence must record:**

- [ ] Fills (IOC), SL/TP placement, the +0.75R broker-side BE ratchet (`TRADE_ACTION_SLTP`), the 240-min time stop (market close), rejection handling, disconnect behaviour, restart durability (kill and restart mid-run), position/deal reconciliation (magic filter, ticket↔trade persistence, realized P&L from broker deals), the kill switch, and 48 h of stable running.
- [ ] Create `docs/DEMO-EVIDENCE.md` (**new file, redacted** — no account id, server, login or balance): what ran, when, each bullet above with its result, and where the raw logs live (outside git).
- [ ] Then `python3 tools/live_readiness.py` flips `demo_evidence` to PASS → scorecard **18 PASS / 0 TODO / 2 MANUAL**. **The gate stays CLOSED** — `cost_model` and `edge_evidence` remain MANUAL and blocking. A green demo does not open the gate.

**Collected from the same run (promotes `cost_model`):**

- [ ] Demo fills with commission/slippage detail, or a broker statement — the only evidence that can promote the two unobservable cost legs (A6). Any re-costing goes in a dated amendment written **before** it is applied.

## 4. Time-gated evidence (no action shortens this; listed so nobody tries)

- [ ] `cost_model` (MANUAL) — promotable only by demo fills / a broker statement (§3), never by analysis.
- [ ] `edge_evidence` (MANUAL) — requires a **completed pre-registered forward window with positive net expectancy** on one unchanged strategy. The readiness view estimates the independent edge reassessment at ~61–122 days out; G2 (real money) at ~6–12 months, and only with explicit owner approval. A green scorecard is never permission.

## 5. Owner-only backlog (no host work required)

**2026-12-20 state:** A8 definition confirmed by owner on 2026-12-13; only private observation collection remains (see `docs/ANALYSIS-2026-12-13-a8-manual-pressure-hold-rule.md`). Feed precondition is currently NOT clean: three BOTH FEEDS DOWN intervals in the trailing 14 days; see `docs/REVIEW-2026-12-20-state-refresh.md`.

- [x] **A8 definition — confirmed 2026-12-13** (merged PR #83); the rule is observation-only and does not change a gate or strategy. Remaining evidence collection is not a decision. See `docs/ANALYSIS-2026-12-13-a8-manual-pressure-hold-rule.md`.
- [ ] **E2** — post-`2026-12-01` pre-registration candidate: BE-ratchet removal/raise + cooldown-leak closure, single variable, costed at **$0.57** RT (`docs/ANALYSIS-2026-11-27-reversal-pain-points.md`).
- [ ] **E1** — (host action, unblocked any time): 365+ day MT5 M1 history dump (`tools/mt5_history_dump.py` → `tools/history_to_log.py` → `python3 -m goldbot --bars`) for large-N M15/H1 validation — the top offline research priority; the checked-in `goldbot --compare` has only 7 M15 / 1 H1 trades.
- [ ] **G2** — real-money approval: only after durable positive expectancy after realistic costs on a meaningful sample, with explicit owner approval. Never implied by anything in this file.

## 6. Explicitly NOT on this list (and why)

- There is **no readiness code TODO** (0 TODO) — nothing in the gate tooling to "fix"; the pending items are evidence, not engineering.
- Do not edit `trades.csv` / `status.json` to reset the ledger (owner policy 2026-10-30: **no rebaseline ever** — let it go negative).
- Do not re-judge closed judgements (the 2026-10-19 struct-stop screen; the gap-ride count 10/2 REACHED with its judgement closed).
- Do not treat the passed 2026-12-01 date gate as a judgement, a window start, or an automatic cost-basis switch (§1).
