---
type: process
module: General ledger
sources: [https://learn.microsoft.com/en-us/dynamics365/guidance/business-processes/record-to-report-areas, https://learn.microsoft.com/en-us/dynamics365/finance/general-ledger/general-ledger, https://learn.microsoft.com/en-us/dynamics365/finance/general-ledger/financial-dimension-sets, https://learn.microsoft.com/en-us/dynamics365/finance/cash-bank-management/settlement-overview]
updated: 2026-12-23
---

# Record to report

**One line:** Record to report turns recorded activity into reconciled balances and financial statements.

## Follow a month-end difference

A **subledger** holds detailed transactions, such as amounts open per
vendor. Compare like-for-like balances with the corresponding ledger
accounts for the same company, currency basis and cut-off.

```mermaid
flowchart TD
  S[Finalize subledger activity] --> J[Record period adjustments]
  J --> R[Reconcile balances]
  R -->|Difference| I[Trace documents and dates]
  I --> R
  R -->|Agreed| T[Review trial balance]
  T --> F[Close and report]
```

## Work a reconciliation

Contoso's AP detail totals 980 and the corresponding liability is
1,000, both shown as positive amounts owed. Explain the 20 difference
with evidence. Compare posting dates, included accounts and individual
vouchers. If an entry for 20 lies outside one report's filter, align
filters and rerun before proposing any adjustment. Keep both snapshots.

Period processes can include accruals, currency revaluation and, where
required, consolidation across companies. This teaching sequence omits
organization-specific approvals and closing schedules.

## Common mistake and debugging

Posting a balancing entry before tracing the difference can conceal a filter error. Check scope first and retain unresolved items for review.

## Interview and active recall

- **Interview:** How does reconciliation differ from settlement? Reconciliation compares balances. Settlement applies transactions to each other.
- **Recall:** Which three filters should match before comparing AP and GL?

## Microsoft Learn

- [Overview of the Record to report business process areas](https://learn.microsoft.com/en-us/dynamics365/guidance/business-processes/record-to-report-areas)
- [General ledger home page](https://learn.microsoft.com/en-us/dynamics365/finance/general-ledger/general-ledger)
- [Financial dimension sets](https://learn.microsoft.com/en-us/dynamics365/finance/general-ledger/financial-dimension-sets)
- [Settlement overview](https://learn.microsoft.com/en-us/dynamics365/finance/cash-bank-management/settlement-overview)

## Related

- [[general-ledger]]
- [[accounts-receivable]]
- [[accounts-payable]]
- [[period-close]]
- [[learn-ledger]]
