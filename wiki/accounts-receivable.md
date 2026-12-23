---
type: module
module: Accounts receivable
sources: [https://learn.microsoft.com/en-us/dynamics365/guidance/business-processes/order-to-cash-areas-overview, https://learn.microsoft.com/en-us/dynamics365/finance/cash-bank-management/settlement-overview]
updated: 2026-12-23
---

# Accounts receivable

**One line:** Accounts receivable (AR) tracks customer invoices, payments, credits and unpaid balances.

## A payment arrived but the invoice is open

A Contoso customer has a 300 invoice and pays 200. Assume one currency
and no discounts or adjustments. Settlement applies transactions to
each other. Compare two possible states.

| State | Open invoice | Unapplied payment | Net due |
| --- | --- | --- | --- |
| Before application | 300 | 200 credit | 100 |
| After application | 100 | 0 | 100 |

The same net customer balance can hide different open documents.
Collections staff need both views before contacting the customer.

## Investigate in order

Confirm customer and company → locate posted payment → identify the
invoice selected for settlement → review adjustments and residuals.
Automatic and manual settlement can happen at different times. A
discount or a write-off can close a difference, so verify the actual
settlement transactions before treating a small residual as an error.

## Common mistake and debugging

A bank receipt alone does not identify the invoice cleared. Trace allocation and compare the open transactions before asking for a second payment.

## Interview and active recall

- **Interview:** Why did the net balance stay constant? Applying the existing credit changed the open items.
- **Recall:** How would an unapplied credit of 300 affect a 300 invoice and the net balance?

## Microsoft Learn

- [Overview of the Order to cash end-to-end business process](https://learn.microsoft.com/en-us/dynamics365/guidance/business-processes/order-to-cash-areas-overview)
- [Settlement overview](https://learn.microsoft.com/en-us/dynamics365/finance/cash-bank-management/settlement-overview)

## Related

- [[order-to-cash]]
- [[record-to-report]]
- [[accounts-payable]]
- [[posting-profiles]]
- [[learn-operations]]
