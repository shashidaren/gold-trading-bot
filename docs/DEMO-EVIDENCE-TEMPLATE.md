# DEMO-EVIDENCE (TEMPLATE — fill with REAL demo data, then rename to DEMO-EVIDENCE.md)

> This file is a skeleton. `live_readiness.py` flips `demo_evidence` to PASS only when a
> real `docs/DEMO-EVIDENCE.md` exists. Do NOT rename this to `DEMO-EVIDENCE.md` until it
> contains genuine DEMO-account results — faking it defeats the gate's purpose.
> Required scope (from `tools/live_readiness.py`): fill, SL/TP, BE/time management,
> restart, rejection, disconnect and reconciliation on a DEMO account.

## Run metadata
- Account: DEMO (broker/account id REDACTED — no identifiers in Git)
- Separate data dir: <path, host-local>
- Strategy/parameters: unchanged vs registered window <id>
- Window: <start> → <end> (UTC)
- Trades taken: <n> · decided: <tp>/<sl> · win rate: <%>

## 1. Fill quality
- Mean slippage vs quoted: <value> · max: <value> · note rejected fills separately.

## 2. SL / TP execution
- SL filled at/near stop: <count>/<count> · TP: <count>/<count>.

## 3. BE and time-based management
- BE moves executed as expected: <yes/no + detail>.

## 4. Restart / recovery
- After a bot restart mid-trade: position + stops restored correctly: <yes/no>.

## 5. Rejection and disconnect handling
- Order rejections handled: <yes/no> · disconnect recovered without orphaned orders: <yes/no>.

## 6. Reconciliation vs broker statement
- Bot ledger vs broker statement match: <yes/no, with discrepancy if any>.

## Verdict
- Demo evidence sufficient to promote `demo_evidence` to PASS: <yes/no>.
