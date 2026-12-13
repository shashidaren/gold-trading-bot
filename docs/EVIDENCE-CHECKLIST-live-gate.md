# LIVE-gate evidence checklist (owner → host commissioning)

**Date:** 2026-12-13 · **Owner-side action:** these three `live_readiness.py` MANUAL
items are **evidence/host-blocked, not decision-blocked** — they cannot be cleared by a
value or a sign-off. They need real data the host/operator must produce. The owner's
role is to commission the host with this exact spec. **Do NOT create `DEMO-EVIDENCE.md`
to satisfy the check — that would fake the gate.**

Current state (from `tools/live_readiness.py`):
`17 PASS / 0 TODO / 3 MANUAL` → LIVE GATE **CLOSED**.

## 1. `cost_model` — measured all-in cost
- **Missing:** commission + slippage legs are unobservable from a quotes CSV.
- **Already done:** `docs/ANALYSIS-2026-11-22-a6-all-in-cost-model.md` models all four
  legs; `docs/REVIEW-2026-11-22-a6-cost-decision.md` records the owner decision
  ($0.40 stays registered for the current `structstop1.5` window; $0.57 applies from
  2026-12-01).
- **Owner/host to provide:** a **broker statement or DEMO fills** showing realised
  commission + slippage per side. Only that promotes the two unobservable legs. The
  check stays MANUAL by design until then.

## 2. `demo_evidence` — demo-account execution evidence
- **Missing:** no `docs/DEMO-EVIDENCE.md` (the exact file the gate looks for).
- **Host/operator task:** run the strategy on a **DEMO account in a separate data dir**
  and produce the report covering, at minimum:
  - fill quality (slippage vs quoted)
  - SL / TP execution
  - BE and time-based management
  - restart / recovery behaviour
  - rejection and disconnect handling
  - reconciliation vs the broker statement
- **To prepare:** `docs/DEMO-EVIDENCE-TEMPLATE.md` is a fill-in skeleton for the host.
  Rename to `docs/DEMO-EVIDENCE.md` **only after** real DEMO data is in it.

## 3. `edge_evidence` — independent forward sample, positive net expectancy
- **Missing:** the paper book is net-negative after cost.
- **Requires:** a **completed pre-registered forward window** on one unchanged strategy
  (Track A, EXECUTION-PLAN §3). This needs data + time, not a decision.
- **Owner/host:** keep the feed healthy (see owner_reminder urgent feed/handoff items)
  and let a registered window elapse with the strategy unchanged.

## Recommended owner next step
1. Confirm A8 (see `docs/ANALYSIS-2026-12-13-a8-manual-pressure-hold-rule.md`).
2. Hand this checklist + the DEMO template to the host for the DEMO run and a broker
   statement. None of the three gates can flip until that evidence exists.
