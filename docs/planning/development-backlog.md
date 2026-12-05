# CRM — Development backlog and implementation plan

Version 0.1.0 | Proposed team planning baseline | customer-relationship-management only.

Source: [CRM design baseline](../../strategy/crm-toolkit-design.md) and [AGENTS.md](../../AGENTS.md). M = mandatory for this proposed deliverable; S = optional after mandatory gates. Stable planning IDs are not GitHub issue numbers. Owners/reviewers are proposed. Confirm capacity and actual dates with team. Scope/approval gates remain open; use synthetic data and neutral placeholders. No live deployment or customer contact.

## Delivery gates

- Gate 1: Offline toolkit foundation and fixture validation
- Gate 2: Lifecycle, complaint and review workflows
- Gate 3: Tracking, synthetic evaluation and rollout
- Gate 4: Company walkthrough and toolkit handover

## 5. Implementation backlog

### Wave 1

| ID / issue | Epic | Owner / reviewer | Priority | Depends on |
|---|---|---|---|---|
| CRM-001 — Confirm CRM scope and evidence boundaries | Planning | M7 / M1 | M | — |
| CRM-002 — Initialize versioned toolkit schemas and synthetic fixtures | Foundation | M7 / M8 | M | — |
| CRM-003 — Initialize offline validation and KPI tooling | Foundation | M7 / M8 | M | 002 |
| CRM-004 — Set up automated validation and reproducible pilot smoke | Quality | M8 / M7 | M | 003 |
| CRM-005 — Verify CRM toolkit foundation | Quality | M7 / M8 | M | 001,002,003,004 |

#### Issue acceptance criteria

**CRM-001 — Confirm CRM scope and evidence boundaries**

- Traceability: CRM-R01–06; CRM-D01–04.
- Acceptance: Record assumptions, approval needs and public evidence limitations; distinguish reputation hypothesis from proven cause; no customer data or outreach.
- Review material — [Scope and evidence boundaries](scope-and-evidence-boundaries.md) · [GitHub issue #1](https://github.com/shutter2000-digital/customer-relationship-management/issues/1)

**CRM-002 — Initialize versioned toolkit schemas and synthetic fixtures**

- Traceability: CRM-A01; CRM-T01.
- Acceptance: Create documented CSV headers, enumerations, sample synthetic IDs and dates, separate case/feedback/review-request records; no real contacts.

**CRM-003 — Initialize offline validation and KPI tooling**

- Traceability: CRM-A02; CRM-T01/02.
- Acceptance: Python standard library CLI with safe local fixture inputs, schema/duplicate/reference validation and explicitly synthetic KPI output; no network access or message sending.

**CRM-004 — Set up automated validation and reproducible pilot smoke**

- Traceability: CRM-T01/02/06.
- Acceptance: CI runs unittest, fixture validator and summary generation on sample data; check malformed input fails, empty denominator is N/A and no PII; document commands.

**CRM-005 — Verify CRM toolkit foundation**

- Traceability: CRM-T01/02/06.
- Acceptance: Reviewed PR, clean-clone offline sample validation and KPI smoke, passing CI; no claim of completed pilot or CRM deployment.
- Verification evidence — [Clean-clone results](../../pilot/evaluation/foundation-verification.md) · [GitHub issue #5](https://github.com/shutter2000-digital/customer-relationship-management/issues/5)


### Wave 2

| ID / issue | Epic | Owner / reviewer | Priority | Depends on |
|---|---|---|---|---|
| CRM-006 — Create customer lifecycle and ownership plan | Strategy | M7 / M1 | M | 001,005 |
| CRM-007 — Define complaint and service recovery SOP | Workflow | M7 / M1 | M | 006 |
| CRM-008 — Create neutral review invitation workflow and messages | Workflow | M7 / M1 | M | 006 |
| CRM-009 — Create reusable feedback and complaint templates | Templates | M7 / M5 | M | 007,008 |

#### Issue acceptance criteria

**CRM-006 — Create customer lifecycle and ownership plan**

- Traceability: CRM-R01; CRM-T03.
- Acceptance: Define installation/repair follow-up triggers, responsible role, timing proposals, opt-outs, escalation and closure criteria; validate ownership with company.
- Planning draft — [Customer lifecycle and ownership](../../strategy/customer-lifecycle-and-ownership.md) · [GitHub issue #6](https://github.com/shutter2000-digital/customer-relationship-management/issues/6)

**CRM-007 — Define complaint and service recovery SOP**

- Traceability: CRM-R02; CRM-T03.
- Acceptance: Log, triage, assign, escalate, follow up and close complaints with accountable owner and unresolved states; complaint recovery independent of reviews.

**CRM-008 — Create neutral review invitation workflow and messages**

- Traceability: CRM-R03; CRM-T04.
- Acceptance: Consistent eligible-customer invitation regardless of sentiment; no incentives or review gating, no fabricated messages or automated sending; include opt-out handling.

**CRM-009 — Create reusable feedback and complaint templates**

- Traceability: CRM-R02/04; CRM-T03/04.
- Acceptance: Deliver placeholder-based messages, feedback form and spreadsheet-compatible registers with required fields, instructions and minimal data; no real contact values.


### Wave 3

| ID / issue | Epic | Owner / reviewer | Priority | Depends on |
|---|---|---|---|---|
| CRM-010 — Complete tracking register and KPI definitions | Measurement | M7 / M8 | M | 003,009 |
| CRM-011 — Run synthetic pilot scenarios and improve toolkit | Quality | M7 / M8 | M | 010 |
| CRM-012 — Prepare practical rollout and privacy guide | Handover | M7 / M1 | M | 009,010 |

#### Issue acceptance criteria

**CRM-010 — Complete tracking register and KPI definitions**

- Traceability: CRM-R05; CRM-T02/05.
- Acceptance: Document denominator, date cutoff, duplicates, exclusions, follow-up completion, complaint resolution and invitation coverage; distinguish reviews from invitations; handle no data as N/A.

**CRM-011 — Run synthetic pilot scenarios and improve toolkit**

- Traceability: CRM-T01–06.
- Acceptance: Simulate normal follow-up, complaint, overdue case, opt-out and duplicate entry; demonstrate neutral eligibility and reproducible KPI calculation; record test outcomes.

**CRM-012 — Prepare practical rollout and privacy guide**

- Traceability: CRM-R06; CRM-D01–04.
- Acceptance: Define authorized owners, approved contact channel, access/retention/deletion, training and evaluation plan; compare spreadsheet/manual workflow alternatives; no live activation.


### Wave 4

| ID / issue | Epic | Owner / reviewer | Priority | Depends on |
|---|---|---|---|---|
| CRM-013 — Company walkthrough and adoption decision | Handover | M7 / M1 | M | 011,012 |
| CRM-014 — Deliver toolkit and academic evidence | Handover | M7 / M8 | M | 013 |
| CRM-015 — Evaluate optional authorized dashboard automation | Optional | M7 / M8 | S | 014 |

#### Issue acceptance criteria

**CRM-013 — Company walkthrough and adoption decision**

- Traceability: CRM-T07.
- Acceptance: Obtain feedback on feasibility and role ownership; record approval/changes or pending; no unapproved live contact, review listing edits or claims of rating improvement.

**CRM-014 — Deliver toolkit and academic evidence**

- Traceability: CRM-T01–07.
- Acceptance: Package reusable strategy/SOP/templates, synthetic data and offline tool, reproducible tests and actual evidence; identify remaining validation and adoption decisions.

**CRM-015 — Evaluate optional authorized dashboard automation**

- Traceability: CRM-D04.
- Acceptance: Compare lightweight existing spreadsheet/reporting options; any cloud connection or customer records require a separate approved plan; no new full CRM app.

## 6. Definition of ready and done

Ready: agreed owner, review, dependency or documented mock/scaffold boundary, explicit approval gates, test inputs. Done: reviewed PR, actual checks, evidence and limitations, relevant docs updated, no confidential data. Do not close an issue merely because code exists. A successful synthetic foundation does not establish company adoption. Record actual issue numbers in PR closure references. Keep status in GitHub project, not competing Markdown checklists.

## 7. Parallel work

Start human scope review and technical foundation in parallel. M8 provides shared CI/review capacity across all repositories, not all testing; each developer owns their tests. Keep one main task per person. Track academic evidence centrally, but keep confidential records private. Resolve approval decisions before any live deployment, contact, publishing or production data.
