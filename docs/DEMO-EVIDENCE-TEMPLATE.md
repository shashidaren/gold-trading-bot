# DEMO-EVIDENCE (template — fill only with real DEMO results)

> Do not rename this to `DEMO-EVIDENCE.md` until genuine DEMO-account results are recorded. Do not include account identifiers, server/login, balance, credentials, or raw logs in Git. Keep raw logs outside Git.

## Run metadata
- Account type: DEMO
- Separate host-local data directory: <path, no credentials>
- Strategy/parameters: unchanged from <registered configuration/window>
- Window UTC: <start> → <end> · duration: <hours>
- Trades: <n> · TP/SL/BE/TIME: <counts>

## Execution and recovery evidence
1. **IOC fill quality:** mean/max slippage vs quoted; list rejections separately.
2. **SL / TP:** placement and execution results, with counts and anomalies.
3. **BE + time stop:** +0.75R broker-side ratchet and 240-minute close outcomes.
4. **Rejection handling:** trigger and safe response; confirm no unintended exposure.
5. **Disconnect:** outage/recovery behaviour; check for orphaned positions/orders.
6. **Restart durability:** restart mid-run and verify restored position, stops and state.
7. **Position/deal reconciliation:** compare broker deals, ticket mapping and realized P&L; record discrepancies.
8. **Kill switch:** demonstrate the documented safe stop procedure.
9. **Stability:** document the full 48-hour run and any interruptions.

## Verdict
- Passed / failed / inconclusive: <result>
- Redacted supporting evidence location (host-local, outside Git): <path>
- Operator and UTC completion time: <name/role, timestamp>
