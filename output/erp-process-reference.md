# ERP business process reference

| Process | Document trail | Reconcile | Investigate first |
| --- | --- | --- | --- |
| Purchase | PO → confirmation → receipt → invoice → payment | Ordered, received, matched, settled | [[product-receipts]] and [[vendor-payment-journals]] |
| Sale | Order → packing slip → invoice → payment → settlement | Remaining units and unpaid amount separately | [[accounts-receivable]] |
| Inventory | Received → Purchased, Deducted → Sold | One item and unit per dimension combination | [[inventory-management]] and [[inventory-dimensions]] |
| Inventory value | Running average → inventory close → adjustment | Issue cost before and after close | [[inventory-costing]] and [[posting-profiles]] |
| Close | Subledger → ledger → reconciliation → reporting → period on hold | Company, period, currency basis | [[period-close]], [[account-structures]] and [[financial-dimensions]] |

## Three hand-offs

**Buyer to AP.** Five ordered and four received. Give AP the reference and
quantity. An invoice for five needs a receipt check even at the agreed price.

**Sales to collections.** Ten ordered, six shipped and invoiced at 50.
A settled payment of 200 leaves 100 open on that invoice and four units
awaiting fulfillment, ignoring tax and adjustments.

**AP to GL.** Detail of 980 versus liability of 1,000 leaves 20 to explain.
Align report filters and trace individual entries before adjusting anything.

## Wiki sources

[[procure-to-pay]] · [[order-to-cash]] · [[record-to-report]] · [[inventory-management]] · [[accounts-payable]] · [[accounts-receivable]] · [[general-ledger]] · [[inventory-dimensions]] · [[inventory-costing]] · [[posting-profiles]] · [[period-close]]
