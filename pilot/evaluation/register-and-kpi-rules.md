# Tracking register and KPI definitions

Version 0.1.0 | Synthetic scope and definitions | CRM-R05, CRM-T02, CRM-T05 | [CRM-010](https://github.com/shutter2000-digital/customer-relationship-management/issues/10)

Start from the four [header-only registers](../../templates/tracking/). Preserve header order and use stable, unique primary IDs and valid case references. The offline validator rejects duplicate primary IDs, orphan references, duplicate review invitations for a case, invalid status/date combinations and invitations on contact-ineligible cases. Correct invalid source records before measuring. Multiple feedback records may refer to the same case and count once in feedback coverage. [Register schema](../README.md#register-schema-v1)

## Cutoff and cohorts

Set an inclusive `--as-of` calendar date. Service completion, dates due and dated events count on the cutoff itself. The supplied snapshot supplies current permission and opt-out flags to the calculation for every cutoff. It does not reconstruct earlier consent. The eligible completed cohort comprises completed cases through the cutoff with contact permission and no opt-out. Pending service, completion after the cutoff and contact-ineligible cases are outside this cohort. Complaints are measured independently of contact eligibility and service completion.

| Measure | Numerator or count | Denominator or rule |
| --- | --- | --- |
| Eligible completed cases | Eligible cases completed by cutoff | Count cases. |
| Follow-up completion | Eligible due follow-ups recorded complete by cutoff | Eligible cases with a due date up to and including cutoff. Cases with a future or absent due date are excluded, even if a check-in is already recorded. |
| Overdue follow-ups | Eligible cases with a due date before cutoff and completion absent or after cutoff | Count cases. Follow-ups due on the cutoff become overdue on the following day if still incomplete. |
| Complaint resolution | Complaints opened and resolved by cutoff | All complaints opened by cutoff, including unresolved and escalated complaints. |
| Unresolved complaints | Complaints opened by cutoff and unresolved at cutoff | Count complaints with resolution blank or after cutoff. |
| Review invitation coverage | Distinct eligible completed cases with an invitation by cutoff | Eligible completed cases. An invitation records a request to participate and carries no evidence of a published review. |
| Feedback coverage | Distinct eligible completed cases with feedback by cutoff | Eligible completed cases. Feedback may arrive through several channels. An invitation-specific response rate needs different inputs. |

Display `N/A` for ratios with an empty denominator and zero for an empty count. Record the cutoff and report the numerator and denominator together. The [documented smoke dataset](../README.md#summary-and-cutoff) is the reference for synthetic output. Any authorized operational comparison needs an agreed reporting period, an eligible cohort, permission history and a recorded baseline.
