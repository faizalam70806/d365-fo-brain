---
type: process
module: Accounts payable
sources: [https://learn.microsoft.com/en-us/dynamics365/finance/cash-bank-management/tasks/vendor-payment-overview, https://learn.microsoft.com/en-us/dynamics365/finance/accounts-payable/create-vendor-payments-payment-proposal, https://learn.microsoft.com/en-us/dynamics365/finance/cash-bank-management/settlement-overview]
updated: 2026-12-19
---

# Vendor payment journals

**One line:** A vendor payment journal holds payment lines for review, generation where applicable and posting.

## Prepare a proposal in USMF

A clerk must select invoices due this week for one payment method.
In **Accounts payable → Payments → Vendor payment journal** create
a demo journal and open **Lines → Payment proposal → Create payment proposal**.
A proposal is a selection query.

1. Choose due date, discount date or both. Check the range and vendor
   and payment-method restrictions.
2. Keep preview enabled. Compare invoice IDs and proposed dates before
   choosing **Create payments** to populate the journal.
3. Inspect the payment method and bank account. Generation selects
   matching lines. Use a non-transmitting test setup and stop before
   any real check or file is issued.
4. In the documented flow, authorized staff post approved, generated
   payments and check settlement against open invoices.

## One-off alternative

For one manual line select the vendor and mark an invoice through
**Settle transactions**. Compare the amount marked with the payment
amount. A prepayment can exist before an invoice is chosen.

## Common mistake and debugging

A preview proves only which records qualified. For a missing payment compare the proposal, created line, selected bank and method, posting and settlement in that order.

## Interview and active recall

- **Interview:** Why might an invoice be absent? The proposal may filter by discount date or another method.
- **Recall:** At which step do proposed invoices turn into lines?

## Microsoft Learn

- [Vendor payment overview](https://learn.microsoft.com/en-us/dynamics365/finance/cash-bank-management/tasks/vendor-payment-overview)
- [Create vendor payments by using a payment proposal](https://learn.microsoft.com/en-us/dynamics365/finance/accounts-payable/create-vendor-payments-payment-proposal)
- [Settlement overview](https://learn.microsoft.com/en-us/dynamics365/finance/cash-bank-management/settlement-overview)

## Related

- [[accounts-payable]]
- [[procure-to-pay]]
- [[learn-operations]]
