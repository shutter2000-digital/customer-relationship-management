# Customer lifecycle and follow-up ownership

Version 0.1.0 | Proposed for company verification | CRM-R01, CRM-T03

This plan can be demonstrated with synthetic cases while the scope and foundation are reviewed. The company still needs to confirm the roles, timing and operating process. [CRM-006](https://github.com/shutter2000-digital/customer-relationship-management/issues/6) · [CRM-001](https://github.com/shutter2000-digital/customer-relationship-management/issues/1) · [CRM-005](https://github.com/shutter2000-digital/customer-relationship-management/issues/5)

| Stage | Trigger | Proposed owner | Action and output |
| --- | --- | --- | --- |
| Enquiry and quotation | Customer asks about installation or repair | Existing enquiry owner | Explain the service scope and route the enquiry through the usual process. A quotation or booking alone does not start post-service follow-up. |
| Installation handoff | Technician records completed installation | Technician hands off to service coordinator | Record the completion date and proposed follow-up due date three calendar days later. Use the check-in to ask whether the installation is working as expected and whether care instructions are clear. |
| Repair handoff | Technician records completed repair | Technician hands off to service coordinator | Record the completion date and proposed follow-up due date two calendar days later. Use the check-in to ask whether the original fault has recurred and whether the customer needs support. |
| Follow-up | Eligible completed case has a due date | Service coordinator, with service supervisor as proposed backup | Verify permission for the purpose and channel and check opt-out immediately before contact. Record the result and any next action. Offer service or maintenance guidance when relevant and permitted. |
| Service recovery | A concern arrives during or after follow-up | Service coordinator assigns an owner | Record and route the concern. Alert the service supervisor promptly for safety-related concerns through the company-approved route. Open complaints retain an owner and next action. |

## Follow-up decisions

1. If service is pending or the completion date is unclear, ask the technician or supervisor to confirm the handoff before scheduling. A return visit to finish the job leaves service pending.
2. If permission is absent, unclear or withdrawn, or the customer opts out, stop optional outreach. Record the disposition only in the approved process if adopted. Any customer-initiated complaint continues through an authorized service route. The supervisor resolves uncertainty about a permitted route.
3. If contact is permitted, make a neutral check-in. Record completion once the check-in is carried out. When contact cannot be made, track the outstanding action and refer it to the supervisor under the agreed retry policy. A failed attempt does not count as a completed check-in.
4. If an issue is unresolved, transfer it to the named complaint owner and document the next action. Log the follow-up as completed if the check-in occurred. Keep the complaint open until its own resolution criteria are met.
5. Close the follow-up action with a completed check-in, an opt-out, an ineligible disposition or an owner-approved exhausted attempt. Record operational dispositions in an approved tool if adopted. An exhausted attempt leaves the completion date blank and may still appear overdue in the supplied synthetic snapshot. [Synthetic register rules](../pilot/README.md#register-schema-v1)

The coordinator checks due and overdue work each working day. The supervisor reviews unowned and overdue cases and identifies the next action. Track completed follow-ups among eligible cases due by the reporting cutoff. The synthetic summary also reports how many eligible follow-ups are overdue. Review invitations have separate eligibility and recordkeeping and remain independent of complaint status. [Summary rules](../pilot/README.md#summary-and-cutoff)

During company review, confirm handoff evidence, named owners and coverage, timing and holiday handling, permitted channels, retries, safety escalation and closure authority. Record agreed changes before using the workflow with customers.
