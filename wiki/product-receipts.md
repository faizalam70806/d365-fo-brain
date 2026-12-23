---
type: process
module: Procurement and sourcing
sources: [https://learn.microsoft.com/en-us/dynamics365/supply-chain/procurement/tasks/record-receipt-goods-purchase-order, https://learn.microsoft.com/en-us/dynamics365/finance/accounts-payable/accounts-payable-invoice-matching, https://learn.microsoft.com/en-us/dynamics365/supply-chain/cost-management/physical-financial-updates]
updated: 2026-12-23
---

# Product receipts

**One line:** A product receipt records what arrived against a purchase order and creates a receipt journal.

## Receive four of five in USMF

For an authorized demo order, start with a confirmed quantity of five.
Use **Receive → Product receipt**. Choose the appropriate quantity basis.
Ordered quantity starts from the order. Registered quantity is useful
when goods have already been registered in the warehouse.

1. Enter a receipt reference you can trace back to this delivery.
2. Inspect the lines and set the received quantity to four.
3. Post only in the demo fixture. Reopen the product receipt journals
   and verify the reference, date and four units.
4. Assuming no cancellation or other receipt, one unit remains. When
   it arrives, record it separately and compare the two journals.

## Follow the evidence

Confirmation of five → receipt of four → invoice submitted for five.
Three-way matching compares the invoice quantity with matched receipts.
Inspect the missing unit before deciding how to handle the difference.
For a stocked item distinguish the physical update from the later
financial update.

## Common mistake and debugging

Accepting a default ordered quantity can overstate a partial delivery. Compare warehouse registration, the actual line quantity and any prior receipts before posting another one.

## Interview and active recall

- **Interview:** What proves four arrived in this exercise? The posted receipt journal and line, alongside the delivery evidence.
- **Recall:** Which record would you inspect if the invoice still shows five?

## Microsoft Learn

- [Record the receipt of goods on the purchase order](https://learn.microsoft.com/en-us/dynamics365/supply-chain/procurement/tasks/record-receipt-goods-purchase-order)
- [Accounts payable invoice matching overview](https://learn.microsoft.com/en-us/dynamics365/finance/accounts-payable/accounts-payable-invoice-matching)
- [Physical and financial updates](https://learn.microsoft.com/en-us/dynamics365/supply-chain/cost-management/physical-financial-updates)

## Related

- [[procure-to-pay]]
- [[inventory-management]]
- [[accounts-payable]]
- [[posting-profiles]]
- [[learn-operations]]
