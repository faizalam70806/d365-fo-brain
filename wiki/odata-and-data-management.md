---
type: concept
module: Platform / Integration
sources: [https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/data-entities/data-entities]
updated: 2026-12-05
---

# OData and the Data management framework

**One line:** the two integration paths built on [[data-entities]]:
OData for real-time API calls, and data management for bulk, scheduled
import/export.

## Verified

- **OData** (synchronous): available when an entity has **Enable public
  API** set. It's addressed by its **Public collection name**.
- **Data management** (asynchronous): available when **Enable data
  management capabilities** is set. Data flows through a generated
  **staging table** before reaching the real tables.
- Refresh the entity list in **Data management → Framework parameters →
  Entity settings**.

## [general knowledge]: to verify

- OData URL shape: `https://<environment>/data/<PublicCollectionName>`.
- Data management uses **data projects** (import or export jobs) and can
  be scheduled as recurring batch jobs.

## Related

- [[data-entities]]
