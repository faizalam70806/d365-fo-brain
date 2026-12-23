# D365 F&O technical interview bank

Cover the last column. Give a 60-second answer and a concrete failure
case. Score 0 for a guess, 1 for the mechanism and 2 for a mechanism
with evidence. Repeat weak topics after a day. Maximum 76.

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
| 31 | Why can one item have two average costs in the same company? | A financially tracked dimension, such as warehouse, keeps its cost separate. [[inventory-dimensions]] |
| 32 | A team wants to add cost tracking by warehouse after a year of transactions. What do you warn them about? | The Financial inventory option is locked once transactions exist. Moving the product to another storage group needs zero on-hand and no transactions open for valuation. [[inventory-dimensions]] |
| 33 | Why did cost of goods sold change with no new shipment? | Inventory close replaced the running average estimate with the cost from the valuation method. [[inventory-costing]] |
| 34 | Close warns that an issue was not fully settled. What do you check first? | Receipts whose vendor invoice is still missing. The **Check open quantities** report lists issues that cannot settle. [[inventory-costing]] |
| 35 | Two vendors share a group but post to different accounts. Why? | One has a Table line, which is searched before Group and All. [[posting-profiles]] |
| 36 | Goods were received but there is no ledger voucher. Is that always an error? | No. Receipt posting depends on a parameter and on item model group options. Check those before calling it a defect. [[posting-profiles]] |
| 37 | When would you choose On hold over Permanently closed? | Until adjustments and audits are complete, because only On hold can be reopened. [[period-close]] |
| 38 | Every task in the close workspace is complete. Are the books right? | Not proven. The workspace tracks work. Reconciled balances are the evidence. [[period-close]] |

## Follow-up round

1. Sketch a missing-column investigation. Ask the interviewer which environment was deployed.
2. Defend a negative role test for a report. Explain why an administrator's successful run gives insufficient evidence.
3. Explain which parts of your answer are proposed tests and which you have personally observed.
4. A manager asks why January margin moved in February. Explain it in one minute using an estimate, a final cost and a posting date.

## Wiki sources

[[systest-framework]] · [[debugging-xpp]] · [[inventory-costing]] · [[period-close]]
