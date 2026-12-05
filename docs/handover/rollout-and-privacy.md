# Proposed CRM rollout and privacy guide

Version 0.1.0 | Company verification pending | CRM-R06 | [CRM-012](https://github.com/shutter2000-digital/customer-relationship-management/issues/12)

## Choose the operating workflow

| Option | Operational use | Conditions to verify |
| --- | --- | --- |
| Existing approved service log and manual checklist | Add follow-up, complaint and review invitation steps to staff's usual tools. Compile aggregate counts manually. | Confirm the log can record the owner and next action, protect access, and reconcile aggregate counts to a dated reporting cohort. |
| Company-approved spreadsheet | Use four controlled registers for tracking and optional aggregate views. Assign one person to maintain the master and reconcile counts. | Confirm the organization account and access model, authorized editors and readers, backup and deletion procedures, and separation of restricted records from aggregate views. |
| Offline Python toolkit | Demonstrate schema checks and reproduce summaries from synthetic CSVs. | Use the pinned interpreter and bundled fixtures. Consider real-data use only after separate review of the schema, access controls, permission history and storage. |

Begin with the synthetic rehearsal. For an approved operational pilot, favor the existing approved tool if it can meet the access, recordkeeping and reporting needs. Compare the manual and spreadsheet options using the time staff need to enter and reconcile the same fictional cases. [Synthetic scenarios](../../pilot/evaluation/synthetic-pilot-scenarios.md)

## Record company approvals

| Decision | Company confirmation required before live use |
| --- | --- |
| CRM-D01 | Name the accountable service owner and backup. Agree on triggers, follow-up windows, complaint priority and escalation, shift coverage, and authority to resolve a complaint. |
| CRM-D02 | Approve channels and purposes for service updates, optional feedback and review invitations separately. Record how permission is evidenced, who checks it, how opt-outs are applied across approved tools, and who owns the listing, links and messages. |
| CRM-D03 | Assign the privacy and data owners. Confirm the lawful grounds and notice, minimum fields, storage location, access roles, retention for master records, exports and backups, deletion, recovery testing, and incident reporting. Review vendors and transfers if proposed. Verify applicable provisions and orders at the decision date. [Sri Lanka Data Protection Authority](https://www.dpa.gov.lk/Background) |
| CRM-D04 | Choose the tool and maintenance owner. If approved, record pilot purpose, scope, time window, participants, review dates, training, metrics and stop criteria. |

Keep contact details and raw service records in the approved operational system with access granted to named roles. Restrict exports and confirm who can restore backups or remove records. Publish only approved aggregate views with no drill-down to contact or complaint records. Record the approver, date, outcome, restrictions and evidence locator for every decision. Keep private material in the approved location.

## Rehearse, evaluate and decide

1. The proposed service lead walks staff through a completed job, an opt-out, an overdue case and a complaint escalation using fictional cases. Ask participants to show who owns the next action and where permission is checked.
2. The proposed data owner checks access, retention and recovery with dummy records. The proposed reporting owner reconciles the fixed-cutoff summary and tests the excluded and empty cohorts.
3. At the company walkthrough, confirm whether to revise, defer or authorize an operational pilot. If authorized, record the baseline and review dates before optional messages begin. Monitor follow-up completion, unresolved complaints, complaint resolution, feedback participation, invitation coverage and incidents. [KPI rules](../../pilot/evaluation/register-and-kpi-rules.md)
4. Pause operational use if permission cannot be verified, opt-outs fail, records are exposed, escalation becomes unowned, or the company withdraws approval. Route the issue to the approved owner and record how it was resolved before restarting.

Company authorization, named owners, tool selection and any live evaluation remain pending.
