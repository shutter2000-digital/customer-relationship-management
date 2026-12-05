# CRM pilot

The foundation validates four synthetic registers and prints aggregate counts and ratios for a fixed cutoff. These results demonstrate the tool using fictional records. Live use requires company approval.

## Run from the repository root

Use CPython **3.14.10**, the version in `.python-version` and CI. The toolkit and tests use the standard library.

```sh
python --version
python -m unittest discover -s tests
python pilot/tools/toolkit.py validate --data-dir pilot/sample-data
python pilot/tools/toolkit.py summary --data-dir pilot/sample-data --as-of 2026-11-30
```

On Windows, use the full path to the pinned Python executable if `python` resolves to a different installation. A custom data directory must contain all four registers. Use the header-only files under `templates/tracking/` for new synthetic scenarios. Keep generated output separate from inputs. If saving a report, redirect standard output to a file in an existing `test-results/` directory, which Git ignores.

## Register schema v1

Use comma-delimited UTF-8 files. A UTF-8 BOM and LF or CRLF line endings are accepted. Copy each ordered header exactly, then supply the same number of fields on every row. Use empty cells only for optional fields. Field values and enumerations are case-sensitive. Identifiers have the listed prefix followed by three to eight ASCII digits. Each primary identifier is unique within its register. All `case_id` references must exist in `cases.csv`.

Date fields use valid calendar dates in `YYYY-MM-DD` format. Dates are calendar days without time or time zone. The validator checks all rows before reporting. Invalid data exits with a nonzero status and identifies the file and, where available, the line and invalid field or rule. Diagnostics use fixed descriptions.

### `cases.csv`

| Column | Accepted values and meaning |
| --- | --- |
| `case_id` | Required synthetic case key with prefix `SYN-C` |
| `service_type` | `installation` or `repair` |
| `completed_on` | Optional service completion date. Empty means pending service. |
| `contact_permission` | Explicit `yes` or `no` for the supplied snapshot |
| `opt_out` | Explicit `yes` or `no`. An opt-out overrides permission. |
| `followup_due_on` | Optional planned date on or after service completion. It may remain recorded for a case currently excluded from contact. |
| `followup_completed_on` | Optional completed date on or after service completion. Requires a due date, permission, and no opt-out in the supplied snapshot. Completion may precede the due date. |

Pending service has empty follow-up dates.

### `complaints.csv`

| Column | Accepted values and meaning |
| --- | --- |
| `complaint_id` | Required synthetic complaint key with prefix `SYN-CMP` |
| `case_id` | Required case reference |
| `opened_on` | Required date the complaint was opened |
| `priority` | `low`, `medium`, or `high` |
| `status` | `open`, `in_progress`, `resolved`, or `escalated` |
| `owner_role` | `service_coordinator` or `service_supervisor`, provisional roles |
| `resolved_on` | Required for `resolved`, on or after `opened_on`. Empty in other states. |

### `feedback.csv`

| Column | Accepted values and meaning |
| --- | --- |
| `feedback_id` | Required synthetic feedback key with prefix `SYN-F` |
| `case_id` | Required case reference |
| `received_on` | Required date feedback was received |
| `channel` | `form`, `phone`, `in_person`, or `email` |
| `rating` | Optional single digit from `1` to `5` |

Complaints and feedback can be recorded while service is pending. Multiple feedback records can reference one case.

### `review_requests.csv`

| Column | Accepted values and meaning |
| --- | --- |
| `request_id` | Required synthetic invitation key with prefix `SYN-R` |
| `case_id` | Required reference to a completed case with contact permission and no opt-out in the snapshot. One invitation per case. |
| `requested_on` | Required date on or after service completion |
| `channel` | `email`, `phone`, `in_person`, or `message` |

Invitation validation uses completion and contact flags. Feedback ratings and complaint states have no effect on eligibility.

## Summary and cutoff

The cutoff day is inclusive for completion, due dates, and recorded events. Eligible cases have completed service by the cutoff, permission `yes`, and opt-out `no`. The tool applies the supplied flags to every cutoff. Consent and status history would require different inputs and company-approved policy.

| Output | Calculation |
| --- | --- |
| Eligible completed cases | Number of cases that satisfy completion and contact eligibility |
| Follow-up completion | Eligible follow-ups completed by cutoff divided by eligible follow-ups due by cutoff. Cases without a due date are outside this cohort. |
| Overdue follow-ups | Eligible follow-ups due before the cutoff day with completion absent or after the cutoff |
| Complaint resolution | Complaints resolved by cutoff divided by complaints opened by cutoff |
| Unresolved complaints | Complaints opened by cutoff with resolution absent or after the cutoff |
| Review invitation coverage | Distinct eligible cases with an invitation by cutoff divided by eligible completed cases |
| Feedback response | Distinct eligible cases with feedback by cutoff divided by eligible completed cases |

Ratios with a zero denominator display `N/A`. Invitation coverage and feedback response use case counts. Published reviews and customer outcomes are outside these measurements.

Use the [tracking and KPI definitions](evaluation/register-and-kpi-rules.md) when preparing a measurement or reviewing exclusions.

The bundled scenario produces this output at the smoke cutoff:

```text
Synthetic CRM summary (as of 2026-11-30)
Contact eligibility uses the supplied snapshot.
Eligible completed cases: 5
Follow-up completion: 2/4 (50.0%)
Overdue follow-ups: 2
Complaint resolution: 1/4 (25.0%)
Unresolved complaints: 3
Review invitation coverage: 3/5 (60.0%)
Feedback response: 3/5 (60.0%)
```
