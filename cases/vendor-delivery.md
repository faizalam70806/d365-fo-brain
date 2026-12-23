# Vendor delivery management · three code studies

**Evidence boundary.** These are observations from the public project at
`10aad315`. All FAZ objects and rules belong to this project. Standard
concepts are linked to the [wiki](../wiki/index.md). The project's
[verification ledger](https://github.com/faizalam70806/D365FO-Vendor-Delivery-Management/blob/10aad315d63993b7dc0053e87c1a6dd3c0d501c9/VALIDATION.md) reports 10 Python
rule scenarios and 8 source checks passed offline. Native metadata load,
X++ compilation, synchronization, deployment, seven SysTests and runtime
acceptance remain pending. No runtime behavior below has been verified.

## 1 · From a purchase order to a case

**Problem.** The buyer wants to see late lines for the selected purchase
order without changing the receipt process.

**Standard concepts.** [[forms-and-patterns]], [[menu-items]], [[queries]]
and [[product-receipts]] explain the UI, entry point, selection and
receiving evidence.

**Project trace.** The [PurchTable.FAZDeliveryManagement](https://github.com/faizalam70806/D365FO-Vendor-Delivery-Management/blob/10aad315d63993b7dc0053e87c1a6dd3c0d501c9/Metadata/FAZDeliveryManagement/FAZDeliveryManagement/AxFormExtension/PurchTable.FAZDeliveryManagement.xml)
extension adds a display button bound to PurchTable. The
[FAZDeliveryCase](https://github.com/faizalam70806/D365FO-Vendor-Delivery-Management/blob/10aad315d63993b7dc0053e87c1a6dd3c0d501c9/Metadata/FAZDeliveryManagement/FAZDeliveryManagement/AxForm/FAZDeliveryCase.xml) form checks the incoming dataset and
record before adding a PurchId range. The escalation menu path also
supplies a status filter. The [FAZDeliveryCase](https://github.com/faizalam70806/D365FO-Vendor-Delivery-Management/blob/10aad315d63993b7dc0053e87c1a6dd3c0d501c9/Metadata/FAZDeliveryManagement/FAZDeliveryManagement/AxTable/FAZDeliveryCase.xml) table
uses SourceLine for the purchase line reference. Two lines on one PO
must be distinguishable even when their header number matches.

**Proposed test.** Give the buyer one PO with a received line and a late
line, and another PO with a different late line. Trace the caller record
and effective ranges when entering from the first PO and the general
worklist. Compare the company too. A range narrows a view. It cannot
replace authorization.

## 2 · Find late lines and explain escalation

**Standard concepts.** [[sysoperation-framework]], [[batch-processing]]
and [[transactions-and-exceptions]] describe execution and durability.
A scan can detect the passage of time even if nobody edits a record.

**Project trace.** [FAZDeliveryController](https://github.com/faizalam70806/D365FO-Vendor-Delivery-Management/blob/10aad315d63993b7dc0053e87c1a6dd3c0d501c9/Metadata/FAZDeliveryManagement/FAZDeliveryManagement/AxClass/FAZDeliveryController.xml) selects
`SysOperationExecutionMode::Synchronous` and calls `startOperation()`.
[FAZDeliveryBatchService](https://github.com/faizalam70806/D365FO-Vendor-Delivery-Management/blob/10aad315d63993b7dc0053e87c1a6dd3c0d501c9/Metadata/FAZDeliveryManagement/FAZDeliveryManagement/AxClass/FAZDeliveryBatchService.xml) exposes parameterless `runScan()`,
captures the session date and loads the company policy. Confirm a real
scheduled run separately in batch history.

```mermaid
flowchart TD
  A[Validate policy] --> B[Recheck active cases]
  B --> C[Discover other overdue open PO lines]
  B --> D[Evaluate one line in a transaction]
  C --> D
  D --> E{Still late}
  E -->|No| F[Resolve existing active case]
  E -->|Yes| G[Compute severity and escalation]
  G --> H[Save change and history when applicable]
```

[FAZDeliveryRules](https://github.com/faizalam70806/D365FO-Vendor-Delivery-Management/blob/10aad315d63993b7dc0053e87c1a6dd3c0d501c9/Metadata/FAZDeliveryManagement/FAZDeliveryManagement/AxClass/FAZDeliveryRules.xml) prefers ConfirmedDlv over DeliveryDate. An
open backorder line needs positive remaining physical quantity and a
past due date. Predict outcomes below with default thresholds for a
fresh eligible case unless stated otherwise.

| Input | Expected from the source |
| --- | --- |
| Due today | No new exception |
| 3 / 4 days late | Low / Medium |
| 7 / 8 days late | Medium / High |
| 14 / 15 days late | High / Critical, critical escalates |
| High with a promise today | Promise alone does not trigger escalation today |
| Same open case tomorrow with missed promise | Escalation condition true |
| Previously late, now cancelled or fully received | Recheck should resolve the active case |

[FAZDeliveryService](https://github.com/faizalam70806/D365FO-Vendor-Delivery-Management/blob/10aad315d63993b7dc0053e87c1a6dd3c0d501c9/Metadata/FAZDeliveryManagement/FAZDeliveryManagement/AxClass/FAZDeliveryService.xml) re-reads each line inside a transaction.
The code bounds conflict retries and compares RecVersion on user actions.
A reopened case clears owner and promise. Resolution can follow a date
change, so use a receipt journal to establish actual delivery. The
[design notes](https://github.com/faizalam70806/D365FO-Vendor-Delivery-Management/blob/10aad315d63993b7dc0053e87c1a6dd3c0d501c9/docs/DESIGN.md) distinguish the queue from
formal [[workflow-framework|workflow]] approval.

**Proposed test.** Run twice with unchanged inputs, then race two scans
on a new candidate. Check unique case and history counts after sync.
Force a controlled failure on a later line in an isolated test build.
Verify earlier commits, the failed task and safe rerun independently.

## 3 · Who can print, close and export?

**Standard concepts.** [[security-roles-duties-privileges]], [[ssrs-reports]],
[[rdp-and-temporary-tables]], [[odata-and-data-management]] and
[[systest-framework]] give the platform background.

| Project evidence | Native test to perform |
| --- | --- |
| [FAZDeliveryOfficerPrivilege](https://github.com/faizalam70806/D365FO-Vendor-Delivery-Management/blob/10aad315d63993b7dc0053e87c1a6dd3c0d501c9/Metadata/FAZDeliveryManagement/FAZDeliveryManagement/AxSecurityPrivilege/FAZDeliveryOfficerPrivilege.xml) references follow-up and report. [FAZDeliverySupervisor](https://github.com/faizalam70806/D365FO-Vendor-Delivery-Management/blob/10aad315d63993b7dc0053e87c1a6dd3c0d501c9/Metadata/FAZDeliveryManagement/FAZDeliveryManagement/AxSecurityRole/FAZDeliverySupervisor.xml) includes both duties. [FAZDeliverySupervisorPrivilege](https://github.com/faizalam70806/D365FO-Vendor-Delivery-Management/blob/10aad315d63993b7dc0053e87c1a6dd3c0d501c9/Metadata/FAZDeliveryManagement/FAZDeliveryManagement/AxSecurityPrivilege/FAZDeliverySupervisorPrivilege.xml) references close and policy. | Try a policy change as officer and supervisor with unrelated roles removed. Try closing an active case and a resolved case separately. |
| [FAZDeliveryReportContract](https://github.com/faizalam70806/D365FO-Vendor-Delivery-Management/blob/10aad315d63993b7dc0053e87c1a6dd3c0d501c9/Metadata/FAZDeliveryManagement/FAZDeliveryManagement/AxClass/FAZDeliveryReportContract.xml) exposes Vendor. [FAZDeliveryReportDP](https://github.com/faizalam70806/D365FO-Vendor-Delivery-Management/blob/10aad315d63993b7dc0053e87c1a6dd3c0d501c9/Metadata/FAZDeliveryManagement/FAZDeliveryManagement/AxClass/FAZDeliveryReportDP.xml) filters active cases, accepts blank for all vendors and fills [FAZDeliveryReportTmp](https://github.com/faizalam70806/D365FO-Vendor-Delivery-Management/blob/10aad315d63993b7dc0053e87c1a6dd3c0d501c9/Metadata/FAZDeliveryManagement/FAZDeliveryManagement/AxTable/FAZDeliveryReportTmp.xml) of type TempDB. Its base is SRSReportDataProviderBase. | Compare provider rows with rendered output for one vendor and blank. Check units independently. Do not infer preprocessing from TempDB. |
| [FAZDeliveryCaseEntity](https://github.com/faizalam70806/D365FO-Vendor-Delivery-Management/blob/10aad315d63993b7dc0053e87c1a6dd3c0d501c9/Metadata/FAZDeliveryManagement/FAZDeliveryManagement/AxDataEntityView/FAZDeliveryCaseEntity.xml) declares read-only public collection FAZDeliveryCases. [FAZDeliveryExport](https://github.com/faizalam70806/D365FO-Vendor-Delivery-Management/blob/10aad315d63993b7dc0053e87c1a6dd3c0d501c9/Metadata/FAZDeliveryManagement/FAZDeliveryManagement/AxSecurityPrivilege/FAZDeliveryExport.xml) grants entity read. | Verify metadata and effective company access. Test denial without grants and allowed reads with grants. Check no notes or owner are exposed and writes are denied. |

**Testing exercise.** Map the seven authored methods in
[FAZDeliveryRulesTest](https://github.com/faizalam70806/D365FO-Vendor-Delivery-Management/blob/10aad315d63993b7dc0053e87c1a6dd3c0d501c9/Metadata/FAZDeliveryManagementTests/FAZDeliveryManagementTests/AxClass/FAZDeliveryRulesTest.xml)
to date precedence, open quantity, thresholds, promise, policy, inactive
states and resolution history. None establishes that the report renders
or the entity is reachable. For each acceptance case record revision,
app and platform versions, company, role, expected result, observation and
redacted evidence. Leave the observation pending until executed.
