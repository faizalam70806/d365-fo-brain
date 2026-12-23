---
type: concept
module: Platform / Integration
sources: [https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/data-entities/data-entities, https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/data-entities/odata, https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/fin-ops/data-entities/data-import-export-job, https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/data-entities/recurring-integrations]
updated: 2026-12-19
---

# OData and the Data management framework

**One line:** the two integration paths built on [[data-entities]]:
OData for real-time API calls, and data management for bulk, scheduled
import/export.

## Read one collection

Enable the public API and find the **public collection name** in the
environment's metadata. OData is a synchronous HTTP interface. Check
the exposed fields and every key component before targeting one record.

Illustrative read requests relative to an authorized demo environment,
untested. Confirm the collection first.

```http
GET /data/$metadata
GET /data/Customers?$top=1
```

A missing collection calls for a metadata and deployment check. For an
empty result inspect company context, filters and the caller's access.
A public schema does not grant access. See [[security-roles-duties-privileges]].

## Import a file

Enable data management capabilities. A typical Data Management Framework
(DMF) job follows file → mapping → staging → target. Staging is an
intermediate holding area. Compare rejected rows with target errors.
Resolve referenced master records before rerunning dependent documents.
For recurring integrations, start with a working data project, then
configure and monitor the recurring job.

After deploying new entities into an environment already using data
management, refresh the entity list and wait for completion.
See [[data-entities]] for the path. This check alone cannot prove an
OData call succeeds.

**Interview:** Which route fits a nightly file with rejected rows to review?
Use a data project and retain the job evidence. **Recall:** What two
names would you compare if an HTTP collection disappeared?

## Related

- [[data-entities]]
- [[learn-interfaces]]
