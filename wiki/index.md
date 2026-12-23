---
type: index
updated: 2026-12-23
---

# Index

Start with [[architecture-and-development]], then [[xpp-fundamentals]]
and [[record-buffers]]. Follow a [[procure-to-pay]] document into
[[record-to-report]] and [[period-close]]. Choose your next practice task in the
[roadmap](../output/learning-roadmap.md).

Each topic below has an Obsidian link and a GitHub reading link.
Thematic Learn summaries map each article to the pages using it.
There are no user-supplied raw notes to ingest yet.

## Concepts

- [[account-structures]] · [read](account-structures.md) — An account structure defines the order and allowed combinations of main account and financial dimension segments.
- [[architecture-and-development]] · [read](architecture-and-development.md) — A cloud finance and operations environment runs the application and data behind authenticated entry points.
- [[batch-processing]] · [read](batch-processing.md) — Batch processing runs work as jobs containing one or more tasks, with optional dependencies and recurrence.
- [[chain-of-command]] · [read](chain-of-command.md) — a way to add your own logic before and/or after a standard method by *wrapping* it in an extension class, without changing Microsoft's code.
- [[data-contracts]] · [read](data-contracts.md) — A data contract names the values a producer and consumer agree to exchange.
- [[data-entities]] · [read](data-entities.md) — a business-friendly, de-normalized view over one or more tables (e.g. one "Customer" entity instead of a dozen normalized tables), used for integration, import/export and APIs.
- [[edts-and-enums]] · [read](edts-and-enums.md) — An extended data type (EDT) gives a value business meaning. An enum names a set of choices.
- [[event-handlers]] · [read](event-handlers.md) — static methods that run automatically when a standard event fires (a method is called, a record is inserted, a form opens), letting you react without changing the original code.
- [[extensions-vs-overlayering]] · [read](extensions-vs-overlayering.md) — Extensions add functionality from a separate package. Legacy overlayering replaced standard elements in a higher layer.
- [[financial-dimensions]] · [read](financial-dimensions.md) — accounting attributes (department, cost center, project…) that become **segments of the ledger account**, so you can slice the P&L or trial balance by them.
- [[forms-and-patterns]] · [read](forms-and-patterns.md) — A form presents data and actions. A pattern guides its structure, control properties and layout.
- [[inventory-costing]] · [read](inventory-costing.md) — Inventory costing values each issue at an estimate first, then inventory close settles it against receipts using the item's valuation method.
- [[inventory-dimensions]] · [read](inventory-dimensions.md) — Inventory dimensions describe which variant of an item you hold, where it is and which batch or serial it belongs to.
- [[menu-items]] · [read](menu-items.md) — A menu item gives navigation a named target and can serve as a security entry point.
- [[models-and-packages]] · [read](models-and-packages.md) — a model organizes elements at design time. Its package groups one or more models for compilation and deployment.
- [[number-sequences]] · [read](number-sequences.md) — the engine that generates readable, unique IDs for records and documents: customer accounts, purchase orders, vouchers.
- [[odata-and-data-management]] · [read](odata-and-data-management.md) — the two integration paths built on data-entities: OData for real-time API calls, and data management for bulk, scheduled import/export.
- [[posting-profiles]] · [read](posting-profiles.md) — A posting profile tells the system which main accounts to use when a business document posts to the ledger.
- [[queries]] · [read](queries.md) — A Query describes a selection. QueryRun executes it and moves through its results.
- [[rdp-and-temporary-tables]] · [read](rdp-and-temporary-tables.md) — A report data provider (RDP) uses X++ to prepare a dataset, often by populating a temporary table.
- [[record-buffers]] · [read](record-buffers.md) — A table variable holds the current field values that X++ reads or prepares to write.
- [[security-roles-duties-privileges]] · [read](security-roles-duties-privileges.md) — users get **roles**. Roles can contain **duties**, which group **privileges**. Privileges grant **permissions** on objects.
- [[select-and-joins]] · [read](select-and-joins.md) — A select reads records into buffers. A join decides which records from different sources belong together.
- [[ssrs-reports]] · [read](ssrs-reports.md) — SQL Server Reporting Services (SSRS) renders paginated documents from report data and a design.
- [[sysoperation-framework]] · [read](sysoperation-framework.md) — SysOperation controllers coordinate operations that can be submitted as batch tasks.
- [[systest-framework]] · [read](systest-framework.md) — SysTest runs X++ unit and component tests in a compatible finance and operations runtime.
- [[transactions-and-exceptions]] · [read](transactions-and-exceptions.md) — An X++ transaction groups writes so they commit together or roll back on failure.
- [[workflow-framework]] · [read](workflow-framework.md) — Workflow coordinates a document through a configured process such as approval, with durable state between steps.
- [[xpp-fundamentals]] · [read](xpp-fundamentals.md) — X++ classes put business rules in methods and store state in fields.
- [[xpp-performance]] · [read](xpp-performance.md) — Reduce unnecessary database work while preserving the business behavior of each operation.

## Tables

- [[tables-and-table-relations]] · [read](tables-and-table-relations.md) — A table describes records, fields hold values and a relation describes how records correspond.

## Modules

- [[accounts-payable]] · [read](accounts-payable.md) — Accounts payable (AP) tracks amounts owed to suppliers and how invoices, credits and payments affect them.
- [[accounts-receivable]] · [read](accounts-receivable.md) — Accounts receivable (AR) tracks customer invoices, payments, credits and unpaid balances.
- [[general-ledger]] · [read](general-ledger.md) — The general ledger (GL) classifies a legal entity’s debit and credit entries using a chart of accounts.
- [[inventory-management]] · [read](inventory-management.md) — Inventory transactions distinguish physical movement from financial update for stocked items.

## Processes

- [[order-to-cash]] · [read](order-to-cash.md) — Order to cash follows a customer sale from order through fulfillment, invoicing and collection.
- [[period-close]] · [read](period-close.md) — Period close finishes a period's postings, checks the balances and then stops further posting to that period.
- [[procure-to-pay]] · [read](procure-to-pay.md) — the end-to-end flow from "we need something" to "the supplier is paid". Microsoft's guidance calls the wider version **Source to pay**.
- [[product-receipts]] · [read](product-receipts.md) — A product receipt records what arrived against a purchase order and creates a receipt journal.
- [[record-to-report]] · [read](record-to-report.md) — Record to report turns recorded activity into reconciled balances and financial statements.
- [[vendor-payment-journals]] · [read](vendor-payment-journals.md) — A vendor payment journal holds payment lines for review, generation where applicable and posting.

## How-tos

- [[build-and-deployment]] · [read](build-and-deployment.md) — Application lifecycle management (ALM) tracks a change from source through build, testing, release and support.
- [[database-synchronization]] · [read](database-synchronization.md) — Database synchronization brings the database schema into line with compiled table and view metadata.
- [[debugging-xpp]] · [read](debugging-xpp.md) — A breakpoint pauses a running path so you can inspect inputs, state and the caller.

## Source summaries

- [[learn-extension]] · [read](sources/learn-extension.md) — Read historical layering guidance alongside the current extensibility policy.
- [[learn-interfaces]] · [read](sources/learn-interfaces.md) — The entity article separates API exposure from data management support. The OData article identifies collection and key semantics.
- [[learn-language]] · [read](sources/learn-language.md) — Follow the examples from a typed field to a projected buffer.
- [[learn-ledger]] · [read](sources/learn-ledger.md) — Separate reference numbering from accounting classification.
- [[learn-operations]] · [read](sources/learn-operations.md) — Use the process catalog for scope and the USMF walkthroughs for actions. Receipt journals evidence actual quantities.
- [[learn-runtime]] · [read](sources/learn-runtime.md) — Use the unified tutorial for the cloud development loop.

## Next evidence

- [[queries]] needs target-version confirmation of archived API examples.
- [[sysoperation-framework]] needs a compiled standalone controller walkthrough.
- [[systest-framework]] needs observed results from an authorized runtime.
- [Project studies](../cases/vendor-delivery.md) separate source observations from native acceptance tests.
- [Progress](../PROGRESS.md) records scope, limitations and next actions.
