---
type: process
module: Procurement and sourcing / Accounts payable
sources: [https://learn.microsoft.com/en-us/dynamics365/guidance/business-processes/source-to-pay-overview, https://learn.microsoft.com/en-us/dynamics365/guidance/business-processes/source-to-pay-areas, https://learn.microsoft.com/en-us/dynamics365/guidance/business-processes/source-to-pay-procure-materials-services-overview, https://learn.microsoft.com/en-us/dynamics365/guidance/business-processes/source-to-pay-manage-accounts-payable-overview, https://learn.microsoft.com/en-us/dynamics365/supply-chain/procurement/tasks/record-receipt-goods-purchase-order, https://learn.microsoft.com/en-us/dynamics365/finance/cash-bank-management/tasks/vendor-payment-overview, https://learn.microsoft.com/en-us/dynamics365/finance/accounts-payable/accounts-payable-invoice-matching, https://learn.microsoft.com/en-us/dynamics365/finance/cash-bank-management/settlement-overview, https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/fin-ops/organization-administration/number-sequence-overview, https://learn.microsoft.com/en-us/dynamics365/finance/general-ledger/financial-dimensions, https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/data-entities/data-entities, https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/sysadmin/role-based-security]
updated: 2026-12-23
---

# Procure to pay (Source to pay)

**One line:** the end-to-end flow from "we need something" to "the
supplier is paid". Microsoft's guidance calls the wider version **Source
to pay**.

## One purchasing route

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
| 7 | **Payment** | Record the payment and check settlement separately |

## Follow one partial delivery

In USMF, order five and receive four. Keep the receipt reference and
compare the posted quantity with the invoice. If the invoice says five,
inspect the one-unit difference before authorizing payment.
See [[product-receipts]] and [[accounts-payable]].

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
- Use [[vendor-payment-journals]] to review proposed payments or enter
  a one-off payment. Verify the remaining open balance after settlement.

## Where the other pages fit

- Use [[number-sequences]] for internal document references. Keep the vendor’s invoice reference separate.
- PO lines and invoices can carry [[financial-dimensions]].
- Segregation of duties ([[security-roles-duties-privileges]]): the
  person who creates vendors shouldn't approve their payments.
- Vendors and POs are exposed as master and document [[data-entities]].

## Common mistake and debugging

Treating the order, receipt and invoice as one event hides where a
difference began. Compare quantity and price at each document, starting
with the confirmation. If an invoice looks unpaid after payment, check
whether the payment was settled against it.

## Interview and active recall

- **Interview:** What does three-way matching compare? The invoice lines, the purchase order and the product receipt.
- **Recall:** Draw the route from requisition to payment. Which step is optional?

## Related

- [[number-sequences]]
- [[financial-dimensions]]
- [[security-roles-duties-privileges]]
- [[data-entities]]
- [[learn-operations]]
- [[order-to-cash]]
- [[workflow-framework]]
