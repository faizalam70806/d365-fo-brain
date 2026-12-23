---
type: concept
module: General ledger
sources: [https://learn.microsoft.com/en-us/dynamics365/finance/accounts-payable/vendor-posting-profiles, https://learn.microsoft.com/en-us/dynamics365/finance/accounts-receivable/customer-posting-profiles, https://learn.microsoft.com/en-us/dynamics365/finance/general-ledger/purchase-order-posting]
updated: 2026-12-23
---

# Posting profiles

**One line:** A posting profile tells the system which main accounts to use when a business document posts to the ledger.

## Which account gets the vendor balance?

Contoso buys from vendor V-100, a member of group DOM. Its profile has
three lines. The accounts below are synthetic.

| Account code | Account or group | Summary account | Priority |
| --- | --- | --- | ---: |
| Table | V-100 | 200110 | 1 |
| Group | DOM | 200120 | 2 |
| All | blank | 200100 | 3 |

The most specific match wins, so V-100 posts to 200110. Another DOM
vendor posts to 200120 and everyone else to 200100. Customer profiles
use the same search order.

## Three profiles, three questions

| Profile | Question it answers |
| --- | --- |
| Vendor | Which account holds what we owe? |
| Customer | Which account holds what we are owed? |
| Inventory | Which accounts record stock, receipts and cost? |

The default vendor and customer profiles come from the module parameters
and appear on new document headers, where they can be changed.

## Trace a purchase through the inventory profile

These are the posting types Learn lists for the two purchase events.

| Event | Posting types to look for | What to know |
| --- | --- | --- |
| Product receipt | Cost of purchased materials received. Purchase expenditure, uninvoiced. Purchase, accrual | Reversed by the invoice |
| Vendor invoice | Cost of purchased materials invoiced. Purchase expenditure for product | The first one holds the inventory value on the balance sheet |

A receipt reaches the ledger only when the parameter and item model group
options for it are selected. Otherwise a [[product-receipts|receipt]]
can increase stock with no ledger voucher.

## Common mistake and debugging

A wrong account is often a more specific line you forgot. Read the
profile on the document, then check Table, Group and All in that order.
If a receipt has no voucher, inspect **Post product receipt in ledger**,
**Post physical inventory** and **Accrue liability on product receipt**.
**Posting definitions** can be used instead of profiles, so confirm which
one your environment uses.

## Interview and active recall

- **Interview:** Two vendors in one group post to different accounts. Why? One has a Table line, which outranks the Group line.
- **Recall:** Which posting types from the receipt does the invoice reverse?

## Microsoft Learn

- [Vendor posting profiles](https://learn.microsoft.com/en-us/dynamics365/finance/accounts-payable/vendor-posting-profiles)
- [Customer posting profiles](https://learn.microsoft.com/en-us/dynamics365/finance/accounts-receivable/customer-posting-profiles)
- [Purchase order posting](https://learn.microsoft.com/en-us/dynamics365/finance/general-ledger/purchase-order-posting)

## Related

- [[accounts-payable]]
- [[accounts-receivable]]
- [[general-ledger]]
- [[product-receipts]]
- [[inventory-costing]]
- [[learn-ledger]]
