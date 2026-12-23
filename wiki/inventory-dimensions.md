---
type: concept
module: Inventory
sources: [https://learn.microsoft.com/en-us/dynamics365/supply-chain/cost-management/inventory-costing-faq, https://learn.microsoft.com/en-us/dynamics365/supply-chain/cost-management/physical-financial-updates]
updated: 2026-12-23
---

# Inventory dimensions

**One line:** Inventory dimensions describe which variant of an item you hold, where it is and which batch or serial it belongs to.

## One item, two warehouses

Contoso holds 6 units of a speaker in warehouse A and 4 in warehouse B.
"Ten on hand" is true for the item and wrong for a picker in B.
The dimension values on each transaction explain the difference.

| Dimension group | Answers | Examples |
| --- | --- | --- |
| Product | Which variant? | Configuration, size, color, style |
| Storage | Where is it? | Site, warehouse, location, license plate |
| Tracking | Which exact stock? | Batch number, serial number |

These are separate from [[financial-dimensions]], which classify ledger
entries by attributes such as department.

## Two switches that change behavior

Active dimension → physical tracking → optional financial tracking.

- **Physical inventory** keeps quantities by that dimension. A dimension
  that is active is typically physically tracked too.
- **Financial inventory** keeps cost by that dimension. Site is always
  financially tracked. Location cannot be. Under periodic models such as
  FIFO, batch and serial number can be.

If warehouse is financially tracked, A and B carry separate costs. An
issue from A cannot settle against a receipt in B. If it is not, a
movement between two warehouses in the same site leaves cost unchanged.
See [[inventory-costing]] for what settlement does.

## Common mistake and debugging

Dimension groups are hard to correct later. Once transactions exist, the
Active, Physical inventory and Financial inventory options are locked.
A released product can move to another storage or tracking group only when
on-hand is zero and its transactions are no longer open for valuation.
The product dimension group cannot be changed at all. Decide the
costing level before the first receipt. When a total looks wrong, first
compare the dimensions displayed, then the quantity.

## Interview and active recall

- **Interview:** Why might one item have two average costs? A financially tracked dimension, such as warehouse, separates its cost.
- **Recall:** Name one dimension that is always financially tracked and one that never can be.

## Microsoft Learn

- [Inventory costing FAQ](https://learn.microsoft.com/en-us/dynamics365/supply-chain/cost-management/inventory-costing-faq)
- [Physical and financial updates](https://learn.microsoft.com/en-us/dynamics365/supply-chain/cost-management/physical-financial-updates)

## Related

- [[inventory-management]]
- [[inventory-costing]]
- [[financial-dimensions]]
- [[learn-operations]]
