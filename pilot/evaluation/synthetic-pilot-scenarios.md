# Synthetic pilot scenarios and results

Version 0.1.0 | Executed locally on 6 December 2026 with CPython 3.14.10 | CRM-T01–T06 | [CRM-011](https://github.com/shutter2000-digital/customer-relationship-management/issues/11)

The rehearsal uses the bundled fictional cases and the cutoff `2026-11-30`. Observations below cover register validation and reporting. The proposed staff workflows can use these cases for a walkthrough. The dates in the fixtures exercise edge cases and represent no agreed response targets.

| Scenario | Input or test | Observed result |
| --- | --- | --- |
| Completed follow-up | `SYN-C001` completed an installation and its follow-up before the cutoff. `SYN-C009` completed follow-up on the cutoff itself. | Both count among the two completed follow-ups in the eligible due cohort of four. |
| Complaint and neutral invitation | `SYN-C002` has an escalated complaint, low feedback and a permitted review invitation. `test_invitation_eligibility_ignores_sentiment_and_complaint_status` exercises the rule independently. | Validation accepted the invitation. The complaint remains unresolved at cutoff. |
| Overdue case | `SYN-C002` has a past due date without completion. `SYN-C007` has a past due date and completion after the cutoff. | Both count as overdue. Later completion does not remove a case from this cutoff. |
| Opt-out and denied permission | `SYN-C003` has an opt-out and `SYN-C004` lacks permission. Unit tests attempt invitations and follow-up completions on blocked records. | Both cases fall outside the contact-eligible cohort. Ineligible activity is rejected by validation. |
| Duplicate entry | `test_duplicate_case_and_event_ids_are_rejected` and `test_distinct_request_ids_cannot_repeat_an_invitation_for_a_case`. | Duplicate IDs and repeat requests for the same case are rejected. |
| Empty cohort | `test_empty_registers_report_zero_counts_and_na_ratios`. | Empty counts are zero and ratios are `N/A`. |

## Reproduce and review

```sh
python --version
python -m unittest discover -s tests -v
python pilot/tools/toolkit.py validate --data-dir pilot/sample-data
python pilot/tools/toolkit.py summary --data-dir pilot/sample-data --as-of 2026-11-30
```

All 16 tests passed, the validator accepted the bundled fixtures, and the summary matched the pilot guide. It reported 5 eligible completed cases, follow-up completion 2/4, 2 overdue follow-ups, complaint resolution 1/4 with 3 unresolved complaints, review invitation coverage 3/5 and feedback coverage 3/5. [Expected output](../README.md#summary-and-cutoff) · [KPI definitions](register-and-kpi-rules.md)

For an operations walkthrough, ask the participants to explain who owns the overdue case, how the opt-out stops optional outreach and how the escalated complaint keeps its own route. Record any gaps in the company decision log. These local results supply technical evidence and leave operational feasibility for company review.
