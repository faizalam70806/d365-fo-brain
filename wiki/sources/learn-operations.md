---
type: source-summary
module: Purchasing and sales
sources: ["https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/data-entities/data-entities", "https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/sysadmin/role-based-security", "https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/fin-ops/organization-administration/number-sequence-overview", "https://learn.microsoft.com/en-us/dynamics365/finance/accounts-payable/accounts-payable-invoice-matching", "https://learn.microsoft.com/en-us/dynamics365/finance/accounts-payable/create-vendor-payments-payment-proposal", "https://learn.microsoft.com/en-us/dynamics365/finance/cash-bank-management/settlement-overview", "https://learn.microsoft.com/en-us/dynamics365/finance/cash-bank-management/tasks/vendor-payment-overview", "https://learn.microsoft.com/en-us/dynamics365/finance/general-ledger/financial-dimensions", "https://learn.microsoft.com/en-us/dynamics365/guidance/business-processes/order-to-cash-areas-overview", "https://learn.microsoft.com/en-us/dynamics365/guidance/business-processes/source-to-pay-areas", "https://learn.microsoft.com/en-us/dynamics365/guidance/business-processes/source-to-pay-manage-accounts-payable-overview", "https://learn.microsoft.com/en-us/dynamics365/guidance/business-processes/source-to-pay-overview", "https://learn.microsoft.com/en-us/dynamics365/guidance/business-processes/source-to-pay-procure-materials-services-overview", "https://learn.microsoft.com/en-us/dynamics365/supply-chain/cost-management/fifo-physical-value-marking", "https://learn.microsoft.com/en-us/dynamics365/supply-chain/cost-management/inventory-close", "https://learn.microsoft.com/en-us/dynamics365/supply-chain/cost-management/inventory-costing-faq", "https://learn.microsoft.com/en-us/dynamics365/supply-chain/cost-management/physical-financial-updates", "https://learn.microsoft.com/en-us/dynamics365/supply-chain/cost-management/running-average-cost-price", "https://learn.microsoft.com/en-us/dynamics365/supply-chain/procurement/tasks/record-receipt-goods-purchase-order"]
updated: 2026-12-23
---

# Microsoft Learn · Purchasing and sales

**One line:** Use the process catalog for scope and the USMF walkthroughs for actions. Receipt journals evidence actual quantities.

## Reading notes

Invoice matching compares
price and, for three-way matching, receipt quantity. A payment proposal
selects invoices, while settlement changes open amounts. Inventory status
helps distinguish physical and financial updates on either side of a sale.
The costing articles separate the running average used at posting from the
final cost that inventory close settles.

## Article to topic map

- [Data entities overview](https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/data-entities/data-entities) → [[procure-to-pay]]
- [Role-based security](https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/sysadmin/role-based-security) → [[procure-to-pay]]
- [Number sequences overview](https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/fin-ops/organization-administration/number-sequence-overview) → [[procure-to-pay]]
- [Accounts payable invoice matching overview](https://learn.microsoft.com/en-us/dynamics365/finance/accounts-payable/accounts-payable-invoice-matching) → [[procure-to-pay]], [[product-receipts]], [[accounts-payable]]
- [Create vendor payments by using a payment proposal](https://learn.microsoft.com/en-us/dynamics365/finance/accounts-payable/create-vendor-payments-payment-proposal) → [[vendor-payment-journals]]
- [Settlement overview](https://learn.microsoft.com/en-us/dynamics365/finance/cash-bank-management/settlement-overview) → [[procure-to-pay]], [[accounts-payable]], [[vendor-payment-journals]], [[order-to-cash]], [[accounts-receivable]]
- [Vendor payment overview](https://learn.microsoft.com/en-us/dynamics365/finance/cash-bank-management/tasks/vendor-payment-overview) → [[procure-to-pay]], [[accounts-payable]], [[vendor-payment-journals]]
- [Financial dimensions](https://learn.microsoft.com/en-us/dynamics365/finance/general-ledger/financial-dimensions) → [[procure-to-pay]]
- [Overview of the Order to cash end-to-end business process](https://learn.microsoft.com/en-us/dynamics365/guidance/business-processes/order-to-cash-areas-overview) → [[order-to-cash]], [[accounts-receivable]]
- [Overview of the Source to pay business process areas](https://learn.microsoft.com/en-us/dynamics365/guidance/business-processes/source-to-pay-areas) → [[procure-to-pay]]
- [Overview of the Manage accounts payable business process area within the Source to pay end-to-end scenario](https://learn.microsoft.com/en-us/dynamics365/guidance/business-processes/source-to-pay-manage-accounts-payable-overview) → [[procure-to-pay]], [[accounts-payable]]
- [Source to pay end-to-end overview](https://learn.microsoft.com/en-us/dynamics365/guidance/business-processes/source-to-pay-overview) → [[procure-to-pay]]
- [Procure goods and services overview](https://learn.microsoft.com/en-us/dynamics365/guidance/business-processes/source-to-pay-procure-materials-services-overview) → [[procure-to-pay]]
- [Physical and financial updates](https://learn.microsoft.com/en-us/dynamics365/supply-chain/cost-management/physical-financial-updates) → [[product-receipts]], [[order-to-cash]], [[inventory-management]], [[inventory-dimensions]]
- [Record the receipt of goods on the purchase order](https://learn.microsoft.com/en-us/dynamics365/supply-chain/procurement/tasks/record-receipt-goods-purchase-order) → [[procure-to-pay]], [[product-receipts]], [[inventory-management]]
- [Inventory costing FAQ](https://learn.microsoft.com/en-us/dynamics365/supply-chain/cost-management/inventory-costing-faq) → [[inventory-dimensions]], [[inventory-costing]]
- [Running average cost price](https://learn.microsoft.com/en-us/dynamics365/supply-chain/cost-management/running-average-cost-price) → [[inventory-costing]]
- [FIFO with physical value and marking](https://learn.microsoft.com/en-us/dynamics365/supply-chain/cost-management/fifo-physical-value-marking) → [[inventory-costing]]
- [Inventory close](https://learn.microsoft.com/en-us/dynamics365/supply-chain/cost-management/inventory-close) → [[inventory-costing]]

## Related

[[procure-to-pay]], [[product-receipts]], [[accounts-payable]], [[vendor-payment-journals]], [[order-to-cash]], [[accounts-receivable]], [[inventory-management]], [[inventory-dimensions]], [[inventory-costing]]
