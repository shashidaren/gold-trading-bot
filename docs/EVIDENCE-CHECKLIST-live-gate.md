# LIVE-gate evidence checklist (owner → host commissioning)

**Current state:** `tools/live_readiness.py` reports 17 PASS / 0 TODO / 3 MANUAL; LIVE gate CLOSED. These are evidence- and host-blocked items, not decision-blocked. Do not create `docs/DEMO-EVIDENCE.md` until it contains genuine DEMO results.

## 1. `cost_model` — measured all-in cost

The model covers spread, swap, slippage and commission. Spread is measured and swap computed; commission and slippage remain unobservable from quote data. A broker statement or real DEMO fills showing commission and slippage per side are needed before this evidence can be promoted. The existing A6 decision is documented in `docs/REVIEW-2026-11-22-a6-cost-decision.md`; do not retroactively change any registered bar.

## 2. `demo_evidence` — DEMO execution evidence

Host/operator task: use a DEMO account and separate data directory. Run only after feed acceptance is clean and restart durability has been checked. Record fill quality, SL/TP execution, +0.75R BE management, 240-minute time stop, rejection handling, disconnect/recovery, restart, position/deal reconciliation and kill-switch behaviour, plus 48 hours of stable operation. Use `docs/DEMO-EVIDENCE-TEMPLATE.md`; rename/fill as `docs/DEMO-EVIDENCE.md` only after genuine results are available. Redact account IDs, server/login, and balances; keep raw logs off Git.

## 3. `edge_evidence` — independent positive expectancy

Requires a completed, prospectively registered forward window on one unchanged strategy with positive net expectancy after realistic costs. A larger mixed-era sample, elapsed time, higher win rate, or paper result before costs is not a substitute.

A PASS on any code check is not DEMO evidence or permission to trade real money. G2 remains a separate explicit owner decision.
