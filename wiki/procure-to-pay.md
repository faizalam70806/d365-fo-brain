---
type: process
module: Procurement and sourcing / Accounts payable
sources: [https://learn.microsoft.com/en-us/dynamics365/guidance/business-processes/source-to-pay-overview, https://learn.microsoft.com/en-us/dynamics365/guidance/business-processes/source-to-pay-areas, https://learn.microsoft.com/en-us/dynamics365/guidance/business-processes/source-to-pay-procure-materials-services-overview, https://learn.microsoft.com/en-us/dynamics365/guidance/business-processes/source-to-pay-manage-accounts-payable-overview]
updated: 2026-12-05
---

# Procure to pay (Source to pay)

**One line:** the end-to-end flow from "we need something" to "the
supplier is paid". Microsoft's guidance calls the wider version **Source
to pay**.

## The flow

```mermaid
flowchart LR
  PR[Purchase requisition] --> RFQ[RFQ<br/>optional]
  RFQ --> PO[Purchase order]
  PR --> PO
  AG[Purchase agreement] -.-> PO
  PO --> CF[Confirm PO]
  CF --> RC[Product receipt]
  RC --> INV[Vendor invoice<br/>matching]
  INV --> PAY[Vendor payment]
```

| Step | Document | What happens |
| :--- | :--- | :--- |
| 1 | **Purchase requisition (PR)** | Someone records an internal need; it goes through approval |
| 2 | **RFQ** (optional) | Bids gathered from suppliers |
| — | **Purchase agreement** | A contract for a quantity or amount over time; POs can release against it |
| 3 | **Purchase order (PO)** | Final terms; authorizes the supplier to deliver |
| 4 | **Confirmation** | Confirming an approved PO creates a **confirmation journal**, a snapshot of what was agreed. Later changes can re-trigger approval |
| 5 | **Product receipt** | Goods or services received against the PO |
| 6 | **Vendor invoice** | Created from the confirmed PO (*Pending vendor invoices*). Under **three-way matching**, invoice lines are matched to PO and product receipt. **Simulated posting** prevalidates |
| 7 | **Payment** | Supplier is paid and the invoice settled |

Steps 5 and 7 are only briefly described in the sources; details marked
[general knowledge] below need verifying.

## The six Source-to-pay areas

1. Develop procurement and sourcing strategies
2. Manage supplier relationships
3. Source and contract goods and services
4. Procure goods and services
5. Manage accounts payable
6. Analyze procurement and sourcing

## Accounts payable details

- Invoice entry: vendor invoice journal, invoice journal for non-PO
  invoices, or **invoice register** (to accrue expense early).
- Also covered: disputes, credits, prepayments, promissory notes,
  cancelling or correcting payments, rebates.
- **Invoice capture** can create vendor invoices from images (OCR).
- [general knowledge] Payments are usually made in a **vendor payment
  journal** (Accounts payable → Payments → Vendor payment journal).

## Where the other pages fit

- PO and invoice numbers come from [[number-sequences]].
- Every PO line and invoice carries [[financial-dimensions]].
- Segregation of duties ([[security-roles-duties-privileges]]): the
  person who creates vendors shouldn't approve their payments.
- Vendors and POs are exposed as master and document [[data-entities]].

## Related

- [[number-sequences]]
- [[financial-dimensions]]
- [[security-roles-duties-privileges]]
- [[data-entities]]
