# D365 F&O technical interview bank

Cover the last column. Give a 60-second answer and a concrete failure
case. Score 0 for a guess, 1 for the mechanism and 2 for a mechanism
with evidence. Repeat weak topics after a day. Maximum 60.

| # | Question | Answer checkpoint and source |
| ---: | --- | --- |
| 1 | Why is a static comparison with explicit inputs easy to test? | Every input is explicit and there is no database write. [[xpp-fundamentals]] |
| 2 | Why does an ID's type matter to finance? | The dimension framework uses EDTs to identify references. [[edts-and-enums]] |
| 3 | Why test a missing key in a table relation? | A successful lookup alone never exercises validation. [[tables-and-table-relations]] |
| 4 | Why can a blank group in Locals be misleading? | The select might never have requested it. [[record-buffers]] |
| 5 | Which join finds groups with no customer? | Start with the group and apply an anti-join (`notexists join`). [[select-and-joins]] |
| 6 | What advances a QueryRun result? | The runner's `next()` call. [[queries]] |
| 7 | Why can a nested commit still roll back? | The enclosing transaction still controls durability. [[transactions-and-exceptions]] |
| 8 | Can a form pattern enforce a business rule on imports? | Its scope is the UI. Check the shared validation path. [[forms-and-patterns]] |
| 9 | Why might a menu item redirect affect two screens? | Both may reference the same menu item. [[menu-items]] |
| 10 | Why break before a select that returns no row? | It distinguishes wrong inputs from an unexpected result. [[debugging-xpp]] |
| 11 | Why might a faster query be incorrect? | An inner join might drop customers with no matching group. [[xpp-performance]] |
| 12 | Why can a controller exist with no scheduled task? | It may be invoked interactively, or discovery may return no work. [[sysoperation-framework]] |
| 13 | When can parallel work be unsafe? | Two tasks may own the same row or depend on each other's output. [[batch-processing]] |
| 14 | Why is the user's click insufficient evidence of approval? | Activation crosses a queue and a later decision can still be pending. [[workflow-framework]] |
| 15 | Why test a blank vendor filter separately? | It has agreed business semantics and can change the size of the result. [[data-contracts]] |
| 16 | Why might an old design still print? | The caller may target another design or deployment may be stale. [[ssrs-reports]] |
| 17 | When would you use a post-handler on a report provider? | When enrichment can run once over the completed dataset. [[rdp-and-temporary-tables]] |
| 18 | A warning should start after day three. What defect does a negative day-three assertion catch? | Inclusive comparison at the threshold. [[systest-framework]] |
| 19 | Can an existing department be invalid for one main account? | Yes, existence and combination validity are different checks. [[account-structures]] |
| 20 | Five ordered and four delivered. What proves four were recorded? | The posted receipt journal and line, alongside the delivery evidence. [[product-receipts]] |
| 21 | Why might an invoice be absent from a payment proposal? | The proposal may filter by discount date or another method. [[vendor-payment-journals]] |
| 22 | Can an invoice pass price matching yet fail three-way matching? | Yes, when matched receipt quantity is insufficient. [[accounts-payable]] |
| 23 | Can a fully settled invoice coexist with an open order? | Yes, if only part of the order was invoiced. [[order-to-cash]] |
| 24 | Why can net due stay constant when an existing credit settles an invoice? | Applying the existing credit changed the open items. [[accounts-receivable]] |
| 25 | Why might received goods lack Purchased status? | The vendor invoice has yet to update the receipt financially. [[inventory-management]] |
| 26 | Why review a dimensional trial balance? | It reveals classification errors hidden by a total. [[general-ledger]] |
| 27 | How does reconciliation differ from settlement? | Reconciliation compares balances. Settlement applies transactions to each other. [[record-to-report]] |
| 28 | Why can two users see different data in the same environment? | Company context and security policies matter. [[architecture-and-development]] |
| 29 | What evidence closes a missing-column issue after a schema change? | A successful sync after compilation plus a targeted field test. [[database-synchronization]] |
| 30 | Why preserve an artifact ID alongside a commit? | It identifies what actually reached the target. [[build-and-deployment]] |

## Follow-up round

1. Sketch a missing-column investigation. Ask the interviewer which environment was deployed.
2. Defend a negative role test for a report. Explain why an administrator's successful run gives insufficient evidence.
3. Explain which parts of your answer are proposed tests and which you have personally observed.

## Wiki sources

[[systest-framework]] · [[debugging-xpp]]
