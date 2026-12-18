---
type: process
module: Sales and marketing
sources: [https://learn.microsoft.com/en-us/dynamics365/guidance/business-processes/order-to-cash-areas-overview, https://learn.microsoft.com/en-us/dynamics365/supply-chain/cost-management/physical-financial-updates, https://learn.microsoft.com/en-us/dynamics365/finance/cash-bank-management/settlement-overview]
updated: 2026-12-19
---

# Order to cash

**One line:** Order to cash follows a customer sale from order through fulfillment, invoicing and collection.

## Walk a partial shipment

Contoso sells ten stocked units on credit at 50 each. Six ship first.
Assume invoicing follows shipped quantities with no discounts or tax.

```mermaid
flowchart LR
  O[Order 10] --> S[Packing slip 6]
  O --> L[4 awaiting fulfillment]
  S --> I[Invoice 300]
  I --> P[Payment 200]
  P --> A[Apply 200 to invoice]
  A --> B[Open balance 100]
```

The packing slip represents a physical issue. The sales invoice
represents a financial issue for these items. Collection and settlement
answer different questions. A payment can exist before it is applied.

## Trace two balances

Check the order and packing slip to explain the remaining four units.
Check the invoice and applied amount to explain the remaining 100.
Use the customer and company as well as document numbers when matching
evidence. This is one credit-sale route. Point-of-sale payment can occur earlier.

## Common mistake and debugging

Calculating receivables from all ten ordered units gives 500 and overstates this invoice. Compare shipped, invoiced and settled quantities or amounts separately.

## Interview and active recall

- **Interview:** Can a fully settled invoice coexist with an open order? Yes, if only part of the order was invoiced.
- **Recall:** If the customer pays another 100, what still needs to ship?

## Microsoft Learn

- [Overview of the Order to cash end-to-end business process](https://learn.microsoft.com/en-us/dynamics365/guidance/business-processes/order-to-cash-areas-overview)
- [Physical and financial updates](https://learn.microsoft.com/en-us/dynamics365/supply-chain/cost-management/physical-financial-updates)
- [Settlement overview](https://learn.microsoft.com/en-us/dynamics365/finance/cash-bank-management/settlement-overview)

## Related

- [[accounts-receivable]]
- [[inventory-management]]
- [[procure-to-pay]]
- [[learn-operations]]
