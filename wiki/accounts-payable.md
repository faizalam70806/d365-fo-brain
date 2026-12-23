---
type: module
module: Accounts payable
sources: [https://learn.microsoft.com/en-us/dynamics365/finance/accounts-payable/accounts-payable-invoice-matching, https://learn.microsoft.com/en-us/dynamics365/finance/cash-bank-management/tasks/vendor-payment-overview, https://learn.microsoft.com/en-us/dynamics365/finance/cash-bank-management/settlement-overview, https://learn.microsoft.com/en-us/dynamics365/guidance/business-processes/source-to-pay-manage-accounts-payable-overview]
updated: 2026-12-23
---

# Accounts payable

**One line:** Accounts payable (AP) tracks amounts owed to suppliers and how invoices, credits and payments affect them.

## Separate a price dispute from a quantity dispute

Contoso orders five units at 100 each, receives four and gets an invoice
for five at 103. Ignore tax, charges and discounts. Use an illustrative
net unit price tolerance of 2 percent.

| Test | Evidence | Result |
| --- | --- | --- |
| Unit price | 103 versus 100 | 3 percent above order price |
| Quantity | 5 invoiced versus 4 matched receipts | 1 unsupported unit |

Two-way matching checks price against the order. Three-way adds the
receipt quantity check. Additional total matching and discrepancy
handling depend on policy. These differences alone cannot predict
whether posting is blocked.

## From liability to settlement

Match → resolve discrepancies → post invoice → review payment →
apply settlement. A non-PO service invoice needs its own evidence and
approval route. Never create a fictitious receipt to clear a mismatch.

## Common mistake and debugging

Correcting the price leaves a quantity discrepancy. Inspect the actual matching policy, tolerances and receipt allocation, then reconcile the vendor balance separately.

## Interview and active recall

- **Interview:** Can an invoice pass price matching yet fail three-way matching? Yes, when matched receipt quantity is insufficient.
- **Recall:** Recalculate both tests at a price of 101 and quantity five.

## Microsoft Learn

- [Accounts payable invoice matching overview](https://learn.microsoft.com/en-us/dynamics365/finance/accounts-payable/accounts-payable-invoice-matching)
- [Vendor payment overview](https://learn.microsoft.com/en-us/dynamics365/finance/cash-bank-management/tasks/vendor-payment-overview)
- [Settlement overview](https://learn.microsoft.com/en-us/dynamics365/finance/cash-bank-management/settlement-overview)
- [Overview of the Manage accounts payable business process area within the Source to pay end-to-end scenario](https://learn.microsoft.com/en-us/dynamics365/guidance/business-processes/source-to-pay-manage-accounts-payable-overview)

## Related

- [[vendor-payment-journals]]
- [[product-receipts]]
- [[record-to-report]]
- [[accounts-receivable]]
- [[posting-profiles]]
- [[learn-operations]]
- [[procure-to-pay]]
