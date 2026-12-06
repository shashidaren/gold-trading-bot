# Owner decision — A2 lapsed window, 2026-12-06

## Decision

The owner chose **option B** in this session: “Lets go for b”, in response to the choice documented in `docs/CHECKLIST-2026-12-02-host-actions.md` §1. **Do not deploy under the lapsed 2026-10-26 registration.** Prepare a new dated pre-registration for a reopened `structstop1.5` paper window instead. Under the existing A6 decision, it must specify **$0.57 round trip ($0.285 per side)** before its first trade.

The previous window never started: `CLEAR15_CUTOVER` is `None`, and its 2026-12-01 21:00 UTC date gate passed before deployment. No PASS or FAIL was judged; the expired date is not extended and the original registration is not modified. This choice does not itself establish a new registration, select new thresholds or dates, approve a specific new risk bar, start a window, or authorize deployment or real trading.

## What remains

1. Address the feed incidents first under plan §6: collection 676 shows three unresolved BOTH FEEDS DOWN intervals, including Dec 4, and B5 feed acceptance is not clean. See `docs/REVIEW-2026-12-06-collection-676-refresh.md`.
2. Prepare a new dated registration with a prospective window, explicit sample/date gates, geometry, expectancy and revert criteria, cost and assumptions, and a single-variable freeze. Review and obtain any necessary owner approval before the first trade; never retrofit or backdate it. The original registered rules are historical, not automatically the new bar.
3. Before any eligible deployment, verify the production host is flat at deploy time and follow the approved registration and autosync procedure. A local paper position cannot establish host state. Record the actual host autosync cutover after it occurs, not as a predicted timestamp.

No engine, trading mode, cost default, ledger, or order was changed by this decision. LIVE remains closed pending its separate evidence and owner approval.
