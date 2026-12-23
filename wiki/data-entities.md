---
type: concept
module: Platform / Data management
sources: [https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/data-entities/data-entities, https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/fin-ops/data-entities/data-import-export-job, https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/extensibility/method-wrapping-coc, https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/extensibility/customization-overlayering-extensions]
updated: 2026-12-23
---

# Data entities

**One line:** a business-friendly, de-normalized view over one or more
tables (e.g. one "Customer" entity instead of a dozen normalized tables),
used for integration, import/export and APIs.

## One vendor, one row

Contoso sends its vendor list to another system. The receiver wants one
readable row per vendor. The data behind that row can sit in several
normalized tables. The entity hides that split and gives the integration
one stable shape.

## Two ways they're used

| Scenario | Switch on the entity | How |
| :--- | :--- | :--- |
| **Synchronous** APIs | **Enable public API** | OData services (see [[odata-and-data-management]]) |
| **Asynchronous** bulk import/export | **Enable data management capabilities** | Data management framework, typically via a **staging table** |

The staging table is generated when data management is enabled.

## Five categories

| Category | What it holds | Examples |
| :--- | :--- | :--- |
| Parameter | Single-record setup tables | Module parameters |
| Reference | Simple lookup data | Units, dimensions, tax codes |
| Master | Core business records | Customers, vendors |
| Document | Multi-level working documents | Sales orders, purchase orders, journals |
| Transaction | Posted, read-only history | Posted invoices |

Sequence imports by functional dependency. For example, load a vendor
before a document that references it. Categories alone cannot determine
the full job order.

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

## Common mistake and debugging

Enabling only one switch and testing the other route is a common trap. If
an OData collection is missing, check **Enable public API** and the public
collection name. If an entity is missing in data management, check its
second switch and refresh the entity list.

## Interview and active recall

- **Interview:** Why load vendors before purchase orders? The order references a vendor that must already exist.
- **Recall:** Which switch creates a staging table, and which exposes an API?

## Related

- [[odata-and-data-management]]
- [[chain-of-command]]
- [[extensions-vs-overlayering]]
- [[financial-dimensions]] (dimensions are reference data)
- [[learn-interfaces]]
- [[procure-to-pay]]
