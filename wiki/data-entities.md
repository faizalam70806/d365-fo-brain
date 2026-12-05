---
type: concept
module: Platform / Data management
sources: [https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/data-entities/data-entities]
updated: 2026-12-05
---

# Data entities

**One line:** a business-friendly, de-normalized view over one or more
tables (e.g. one "Customer" entity instead of a dozen normalized tables),
used for integration, import/export and APIs.

## Two ways they're used

| Scenario | Switch on the entity | How |
| :--- | :--- | :--- |
| **Synchronous** APIs | **Enable public API** | OData services (see [[odata-and-data-management]]) |
| **Asynchronous** bulk import/export | **Enable data management capabilities** | Data management framework, via a **staging table** |

The staging table is generated when data management is enabled.

## Five categories

| Category | What it holds | Examples |
| :--- | :--- | :--- |
| Parameter | Single-record setup tables | Module parameters |
| Reference | Simple lookup data | Units, dimensions, tax codes |
| Master | Core business records | Customers, vendors |
| Document | Multi-level working documents | Sales orders, purchase orders, journals |
| Transaction | Posted, read-only history | Posted invoices |

Typical data-migration order: parameter → reference → master → document
[general knowledge].

## Creating one

- Add a **Data entity** item to your Visual Studio project (wizard), or
  right-click a table → **Addins → Create data entity**.
- Wizard fields: Primary data source, Data entity name, Entity category,
  **Public entity name**, **Public collection name**, Enable public API,
  Enable data management capabilities, Staging table.
- Each entity label must be unique.
- Configuration keys are checked at entity, table, table-field and
  entity-field level.
- New entity not showing up? **Data management → Framework parameters →
  Entity settings → Refresh entity list.**

## Extending

Entities can be extended (add fields) and their methods wrapped with
[[chain-of-command]] using `tableStr(...)`.

## Related

- [[odata-and-data-management]]
- [[chain-of-command]]
- [[extensions-vs-overlayering]]
- [[financial-dimensions]] (dimensions are reference data)
