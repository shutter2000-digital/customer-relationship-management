# Optional dashboard and reporting evaluation

Version 0.1.0 | Preliminary comparison for company review | CRM-D04 | [CRM-015](https://github.com/shutter2000-digital/customer-relationship-management/issues/15)

The current offline toolkit produces a dated aggregate summary from synthetic CSVs. Consider a dashboard after the mandatory walkthrough and handover gates, and only if the company identifies a reporting task or recurring bottleneck that the manual summary cannot meet. [Handover](README.md) · [KPI rules](../../pilot/evaluation/register-and-kpi-rules.md)

| Option | Suitable when | Maintenance and access to verify |
| --- | --- | --- |
| Existing manual summary and offline CSV validation | One owner can prepare and reconcile the report at the required cadence. The current synthetic baseline already demonstrates this option. | Agree the report owner, reporting date and reconciliation step. Review any use of operational data separately. |
| Workbook in an approved company tool | Staff need to reconcile counts together, present charts or filter approved aggregate periods. | Confirm named access, export permissions, a workbook maintainer and version/recovery procedures. Keep the aggregate workbook separate from restricted case records. Co-authoring and sharing depend on the company tool and configuration. [Google Drive sharing](https://support.google.com/drive/answer/7166529?hl=en) · [Excel co-authoring](https://support.microsoft.com/en-us/excel/get-started/collaborate-on-excel-workbooks-at-the-same-time-with-co-authoring) |
| Internal BI dashboard fed by an approved aggregate export | Repeated reporting and reconciliation justify additional operational cost and a company owner can maintain it. | Verify license, access to the dashboard and underlying model, retention, refresh and support. Use a reconciled aggregate source and exclude case identifiers, contact details, raw complaints and drill-through to restricted records. [Power BI sharing and semantic model access](https://learn.microsoft.com/en-us/power-bi/collaborate-share/service-share-dashboards) |

## Proposed decision

Defer dashboard work and keep the manual summary for the synthetic demonstration. Reassess after the company walkthrough if staff can describe the unmet task, its frequency and the effort it takes today. Give the reporting owner the fixed-cutoff synthetic dataset and check that a proposed alternative reproduces counts, denominators, overdue handling and `N/A`. If it adds value, record the approved tool, data source, hosting, access, refresh, support owner and rollback path before any live connection. Company authorization and the mandatory gates remain pending.
