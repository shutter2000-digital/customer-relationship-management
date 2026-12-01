# CRM — Strategy, toolkit architecture and evaluation baseline

Version 0.1.0 | Proposed implementation baseline | Customer Relationship Excellence pillar; practical toolkit and synthetic pilot, not a full CRM application.

## Purpose and scope
Provide actionable, low-cost processes for post-installation and post-repair follow-up, feedback, complaint recovery and honest review invitations. Prior public reputation analysis is an observation, not evidence of causality; underrepresentation of satisfied customers is a hypothesis. Do not fabricate rating changes or suppress negative feedback. The company may adopt after review; no real outreach, review listing edits, scraping or live records without explicit approval. Independent of website and IMS.

| ID | Requirement | Acceptance intent |
|---|---|---|
| CRM-R01 | Customer lifecycle and follow-up ownership | Trigger, proposed timing, owner, next action and escalation |
| CRM-R02 | Complaint and service recovery | Log, triage, assign, follow up, resolve or escalate; no forced closure |
| CRM-R03 | Neutral review invitation | Consistent eligible customers regardless of sentiment; opt-outs respected; no incentives or gating |
| CRM-R04 | Reusable forms and message/register templates | Practical placeholders, minimal data, clear instructions |
| CRM-R05 | Tracking and evaluation | Reproducible measures, no-data N/A, synthetic pilot evidence |
| CRM-R06 | Rollout, privacy and handover | Approved owner, access, retention, contact permission, evaluation and adoption decision |

Not included: CRM SaaS, WhatsApp/email integration, automated review messaging, customer database, cloud deployment, production dashboards or cross-repository integration. Use existing approved business tools if adopted.

## Architecture and deliverables
| ID | Design | Implementation boundary |
|---|---|---|
| CRM-A01 | Markdown SOPs, CSV template headers and synthetic fixtures; spreadsheet-compatible registers | `strategy/`, `workflows/`, `templates/{forms,messages,tracking}`, `pilot/sample-data/` |
| CRM-A02 | Optional lightweight offline Python standard-library CLI (proposed baseline tool) | `pilot/tools/`, `tests/`; validation and summary only, no credentials/network/database |
| CRM-A03 | Synthetic evaluation and handover | `pilot/evaluation/`, `docs/handover/`, `docs/decisions/` |

Use Python 3.12+ supported release, pin/document actual test version; no external package dependency required. Provide local commands for validation and summary (e.g. `python pilot/tools/toolkit.py validate --data-dir pilot/sample-data` and `summary --data-dir ... --as-of YYYY-MM-DD`). Keep generated outputs separate from input; output counts/aggregates only. No customer identifiers beyond clearly synthetic opaque IDs. No import of real files to public Git. Validate exact headers, allowed status values, required dates, unique IDs and cross-references. Reject malformed dates, inconsistent states and duplicate IDs with nonzero exit code. Use safe CSV parsing, no formulas, no executable cells, no raw customer data in error messages. Do not add a web app merely to demonstrate the workflow.

## Proposed records (review before pilot)
| Register | Minimum fields | Rules |
|---|---|---|
| `cases.csv` | case_id, service_type, completed_on, contact_permission, opt_out, followup_due_on, followup_completed_on | Synthetic case IDs, installation/repair, permission/opt-out explicit; completion dates optional where pending |
| `complaints.csv` | complaint_id, case_id, opened_on, priority, status, owner_role, resolved_on | Status open/in_progress/resolved/escalated; resolved date required only for resolved; retain unresolved cases |
| `feedback.csv` | feedback_id, case_id, received_on, channel, rating | Optional rating validated within declared scale, no free-text real data in sample |
| `review_requests.csv` | request_id, case_id, requested_on, channel | One invitation per eligible case under proposed policy; do not equate invitations with published reviews |

Templates are reusable, not a mandate to collect these exact fields. Review contact permissions, retention and practical roles with company. No names, emails, phone numbers or real complaint narratives in synthetic fixtures. If production adoption later requires separate contact data, define access, purpose, lawful permission and deletion outside this repository. Use consistent as-of cutoff for the pilot. Keep review eligibility independent of feedback sentiment and complaint status. Respect opt-out and contact permission; no fake reviews, discounts for reviews, pressure, selective invitations, or requests to remove honest feedback.

## Workflows and measurement
Follow-up: completed service → authorized contact check → proposed due date → neutral check-in → log completion or opt-out → escalate unresolved issue. Complaint: intake → classify → assign role → investigate → agreed action → verify resolution or escalate. Review invitation: eligible completed case with permitted contact and no opt-out → neutral request for honest feedback/review → record request without assuming response. Do not make complaint resolution conditional on a review.

| Metric | Proposed calculation as of stated date |
|---|---|
| Follow-up completion | Completed by cutoff / eligible follow-ups due by cutoff |
| Complaint resolution | Resolved by cutoff / complaints opened by cutoff |
| Open complaints | Complaints opened by cutoff not resolved by cutoff |
| Review invitation coverage | Distinct eligible cases with request by cutoff / eligible completed cases by cutoff |
| Feedback response | Distinct eligible cases with feedback by cutoff / eligible completed cases by cutoff (not response-to-invitation rate) |

Exclude future records, handle duplicate events explicitly, and define eligibility from permission/opt-out state; fixture snapshot only, do not claim historical consent reconstruction. Zero denominator = N/A; sample counts are illustrative, not company outcomes. Define due window, priorities and owners as provisional. If real pilot approved later, capture actual consent history and denominator rules before measuring trends.

## Tests and decision gates
| ID | Scenario |
|---|---|
| CRM-T01 | Clean clone, validated synthetic sample, no external network or dependencies |
| CRM-T02 | Duplicate/malformed/orphan rows fail; valid summaries reproducible; empty denominator N/A |
| CRM-T03 | Follow-up, complaint and service recovery SOP includes trigger, owner, escalation, output |
| CRM-T04 | Neutral invitation templates and opt-out; no selective review gating or incentives |
| CRM-T05 | KPI cutoff, overdue, resolution, invitation eligibility and no fabricated review attribution |
| CRM-T06 | CI, synthetic sample smoke and reproducible scenario evidence |
| CRM-T07 | Company walkthrough, adoption decision and limitations recorded |

| Decision | Status |
|---|---|
| CRM-D01 | Approved owners, follow-up timing and escalation channel pending |
| CRM-D02 | Customer contact authorization and opt-out process pending; no live messages |
| CRM-D03 | Access, retention, recovery and data owner pending |
| CRM-D04 | Existing spreadsheet/tool adoption or optional dashboard pending demonstrated need |

Foundation means a reproducible tool and validated synthetic inputs, not a completed customer program. No claims of improved rating, engagement or satisfaction without comparable evidence. Protect M7's time; M8 provides testing support, M1 reviews scope and approval, M5 reviews template usability only when website capacity permits.
