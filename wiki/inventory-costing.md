---
type: concept
module: Cost management
sources: [https://learn.microsoft.com/en-us/dynamics365/supply-chain/cost-management/running-average-cost-price, https://learn.microsoft.com/en-us/dynamics365/supply-chain/cost-management/fifo-physical-value-marking, https://learn.microsoft.com/en-us/dynamics365/supply-chain/cost-management/inventory-close, https://learn.microsoft.com/en-us/dynamics365/supply-chain/cost-management/inventory-costing-faq]
updated: 2026-12-23
---

# Inventory costing

**One line:** Inventory costing values each issue at an estimate first, then inventory close settles it against receipts using the item's valuation method.

## Follow one issue from estimate to final cost

Contoso receives and invoices 10 units at 10.00, then 10 more at 12.00.
It then ships and invoices 5. The item uses FIFO, with no marking, no
other stock and no charges.

| Moment | Calculation | Cost of the 5 issued | Stock value left |
| --- | --- | ---: | ---: |
| Issue is posted | Running average 220 ÷ 20 = 11.00 | 55 | 165 |
| Inventory close | FIFO settles against the first receipt at 10.00 | 50 | 170 |
| Adjustment | 50 − 55 | −5 | +5 |

Nothing moved in the warehouse at close. Only the value changed.

## Read the mechanism

```mermaid
flowchart LR
  R[Receipts] --> A[Running average]
  A --> I[Issue posted at estimate]
  I --> C[Inventory close]
  M[Item model group<br/>valuation method] --> C
  C --> S[Settle issue to receipt]
  S --> G[Adjust ledger if selected]
```

- The **item model group** holds the valuation method, such as FIFO,
  LIFO or weighted average.
- The estimate is (physical amount + financial amount) ÷ (physical
  quantity + financial quantity). Physical values count only when
  **Include physical value** is selected for the item.
- **Marking** ties one receipt to one issue and overrides FIFO order.
- **Recalculation** adjusts values without settling. **Close** settles.
- Close matches within the financially tracked
  [[inventory-dimensions]].

An adjustment posts to the ledger accounts of the original transaction,
even if the item's accounts in [[posting-profiles]] changed afterwards.

## Common mistake and debugging

Treating the posted cost of an issue as final before close gives an early
margin that can move. If close warns that a transaction was not fully
settled, look for receipts whose vendor invoice is still missing. The
**Check open quantities** report lists issues that cannot be settled yet.
Reversing a close starts with the most recent one.
See [[period-close]] for where this step belongs.

## Interview and active recall

- **Interview:** Why did cost of goods change without a new shipment? Inventory close replaced the running average with the FIFO cost.
- **Recall:** Rework the table for an issue of 12 units. The running average gives 132 and FIFO gives 124.

## Microsoft Learn

- [Running average cost price](https://learn.microsoft.com/en-us/dynamics365/supply-chain/cost-management/running-average-cost-price)
- [FIFO with physical value and marking](https://learn.microsoft.com/en-us/dynamics365/supply-chain/cost-management/fifo-physical-value-marking)
- [Inventory close](https://learn.microsoft.com/en-us/dynamics365/supply-chain/cost-management/inventory-close)
- [Inventory costing FAQ](https://learn.microsoft.com/en-us/dynamics365/supply-chain/cost-management/inventory-costing-faq)

## Related

- [[inventory-management]]
- [[inventory-dimensions]]
- [[posting-profiles]]
- [[period-close]]
- [[learn-operations]]
