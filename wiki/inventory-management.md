---
type: module
module: Inventory
sources: [https://learn.microsoft.com/en-us/dynamics365/supply-chain/cost-management/physical-financial-updates, https://learn.microsoft.com/en-us/dynamics365/supply-chain/procurement/tasks/record-receipt-goods-purchase-order]
updated: 2026-12-23
---

# Inventory management

**One line:** Inventory transactions distinguish physical movement from financial update for stocked items.

## Trace one item through two orders

Contoso receives four units and later ships two. Assume zero opening
stock and no other movements. The table follows physical on-hand only.

| Document | Update | Transaction status | Physical units on hand |
| --- | --- | --- | --- |
| Purchase product receipt | Physical increase | Received | 4 |
| Vendor invoice for four | Financial increase | Purchased | 4 |
| Sales packing slip | Physical issue | Deducted | 2 |
| Sales invoice for two | Financial issue | Sold | 2 |

Financial updates change the financial state of the transactions.
Counting each invoice as a second warehouse movement would distort stock.

## Read the sequence

Receipt → financial receipt. Packing slip → financial issue.
Track the particular item, unit and inventory dimensions such as the
location used in your fixture. Compare document dates before concluding
that a physical transaction is missing its invoice. Returns can reverse
direction, so identify the transaction type before reading its sign.

## Common mistake and debugging

Adding boxes and individual units without a conversion produces an invalid total. Reconcile one unit and dimension combination at a time.

## Interview and active recall

- **Interview:** Why might received goods lack Purchased status? The vendor invoice has yet to update the receipt financially.
- **Recall:** Which two documents reduce physical stock and record its financial issue respectively?

## Microsoft Learn

- [Physical and financial updates](https://learn.microsoft.com/en-us/dynamics365/supply-chain/cost-management/physical-financial-updates)
- [Record the receipt of goods on the purchase order](https://learn.microsoft.com/en-us/dynamics365/supply-chain/procurement/tasks/record-receipt-goods-purchase-order)

## Related

- [[order-to-cash]]
- [[product-receipts]]
- [[inventory-dimensions]]
- [[inventory-costing]]
- [[learn-operations]]
