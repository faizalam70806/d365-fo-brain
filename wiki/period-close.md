---
type: process
module: General ledger
sources: [https://learn.microsoft.com/en-us/dynamics365/finance/general-ledger/close-general-ledger-at-period-end, https://learn.microsoft.com/en-us/dynamics365/finance/general-ledger/tasks/mass-financial-period-close, https://learn.microsoft.com/en-us/dynamics365/finance/general-ledger/financial-period-close-workspace, https://learn.microsoft.com/en-us/dynamics365/finance/general-ledger/year-end-close, https://learn.microsoft.com/en-us/dynamics365/supply-chain/cost-management/inventory-close]
updated: 2026-12-23
---

# Period close

**One line:** Period close finishes a period's postings, checks the balances and then stops further posting to that period.

## Close January at Contoso

A vendor invoice dated 30 January arrives on 3 February. If January is
still open, it can post there. If January is on hold, the team decides
whether to reopen it. If January is permanently closed, that choice is gone.
An inventory close dated 31 January also blocks earlier inventory
postings until that close is reversed.

```mermaid
flowchart TD
  M[Finish AP, AR and inventory work] --> I[Run inventory close]
  I --> J[Post remaining journals and adjustments]
  J --> V[Revalue currency and run allocations]
  V --> C[Reconcile and consolidate if needed]
  C --> S[Produce statements]
  S --> H[Set period to On hold]
```

This is a teaching order. Learn describes the general ledger steps as
optional, and each organization sets its own schedule. Inventory close is
required for all inventory models except moving average.
[[inventory-costing]] explains why.

## Know the three statuses

| Status | Can users post? | Can it be reopened? |
| --- | --- | --- |
| Open | Yes, with access | Already open |
| On hold | No | Yes |
| Permanently closed | No | Never |

Statuses are set in **General ledger → Period close → Ledger calendars**,
for one or several legal entities. Module access can also be limited to
one user group while the close is running.

The **Financial period close** workspace tracks tasks, owners, due dates
and dependencies. It organizes the work. A completed task there is not
proof that a balance agrees, so keep the [[record-to-report]]
reconciliation as evidence.

## Year end is a separate step

Year-end close creates opening balances for the new year and moves profit
and loss balances into retained earnings. It can be rerun after late
adjustments, provided the periods can still be reopened.

## Common mistake and debugging

Choosing **Permanently closed** too early blocks every later adjustment.
Use **On hold** until adjustments and audits are complete. If a user
cannot post, check the period status for that legal entity first, then
module access, then the document date.

## Interview and active recall

- **Interview:** How do On hold and Permanently closed differ? Both stop posting. Only On hold can be reopened.
- **Recall:** Name two things to finish before putting a period on hold.

## Microsoft Learn

- [Close the general ledger at period end](https://learn.microsoft.com/en-us/dynamics365/finance/general-ledger/close-general-ledger-at-period-end)
- [Mass financial period close](https://learn.microsoft.com/en-us/dynamics365/finance/general-ledger/tasks/mass-financial-period-close)
- [Financial period close workspace](https://learn.microsoft.com/en-us/dynamics365/finance/general-ledger/financial-period-close-workspace)
- [Year-end close](https://learn.microsoft.com/en-us/dynamics365/finance/general-ledger/year-end-close)
- [Inventory close](https://learn.microsoft.com/en-us/dynamics365/supply-chain/cost-management/inventory-close)

## Related

- [[record-to-report]]
- [[general-ledger]]
- [[inventory-costing]]
- [[learn-ledger]]
