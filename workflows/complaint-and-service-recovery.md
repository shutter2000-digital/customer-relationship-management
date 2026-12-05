# Complaint and service recovery SOP

Version 0.1.0 | Proposed workflow for synthetic rehearsal | CRM-R02, CRM-T03

Use this workflow when a service concern comes in through an approved channel or during a follow-up. Complaints can be logged while service is pending. The company must confirm owners, response windows, permitted channels and emergency routing before live use. [CRM-007](https://github.com/shutter2000-digital/customer-relationship-management/issues/7) · [Lifecycle plan](../strategy/customer-lifecycle-and-ownership.md)

| Step | Proposed owner | Action and expected output |
| --- | --- | --- |
| Intake and acknowledge | Service coordinator | Route enquiries without a reported concern through ordinary service intake. For a complaint, set status to `open`, link a complaint reference to the service case, and record the opened date, owner and next action. Acknowledge through an authorized route. If the case reference is unavailable, route to the supervisor before adding a linked register record. |
| Triage | Service coordinator | Mark minor reported defects `low`, material service disruptions or repeat failures `medium`, and safety concerns or urgent loss of service `high`. Escalate uncertain safety complaints promptly under the company-approved route without asking the customer to diagnose the equipment. |
| Assign and investigate | Service coordinator or service supervisor | Accept ownership, set status to `in_progress`, review the service record and agree the next update. Use the approved service tool for notes, actions and restricted evidence. |
| Escalate | Service supervisor | Set status to `escalated` for urgent, overdue, unresolved or out-of-authority cases. Record who has responsibility and when the next update is due. Hand back to the coordinator only after a documented transfer. |
| Resolve or retain | Current owner | Record the action and authorized update. Use `resolved` and set `resolved_on` only once the agreed corrective action and required confirmation are documented. Retain an open status, owner and next action when confirmation, work or a decision is still pending. |

## Exceptions and review

- For duplicate reports of the same unresolved concern, update the existing complaint and retain its original opened date. If new information calls a resolution into question, have the supervisor reopen the case or approve a linked new incident according to the company's recordkeeping rule. In the synthetic snapshot, an unresolved complaint has a blank resolution date.
- Honor opt-outs for optional messages. Route customer-initiated complaint updates through the authorized service process. Escalate when the owner lacks a permitted route or authority. Complaint recovery continues independently of ratings or review activity.
- Review unresolved cases and promised updates each working day. Report the number unresolved and the share of complaints opened by the cutoff that were resolved by the cutoff. Retain unresolved cases in the denominator and use `N/A` when no complaints were opened by the cutoff. [Register fields and reporting rules](../pilot/README.md)

Test the SOP with synthetic intake, unresolved escalation, missing case reference, and a completed correction. Company review should confirm roles and backup, priority mapping, update timing, evidence of closure and the approved escalation route.
