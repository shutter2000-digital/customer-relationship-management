# CRM scope and evidence boundaries

**Status** — Team proposal for company verification, 6 December 2026. The technical foundation supports a synthetic demonstration. Company decisions and operational adoption are pending. [CRM-001 issue](https://github.com/shutter2000-digital/customer-relationship-management/issues/1)

## Proposed deliverable

Give Shutter 2000 Plus staff a practical way to follow up after completed installations and repairs, collect feedback, resolve complaints, invite honest reviews, and learn from aggregate results. The team can prepare the toolkit and demonstrate it offline while the company reviews the proposal. Use Markdown guidance, placeholder messages and forms, spreadsheet-compatible registers, and synthetic fixtures. Reuse an approved business tool if the company adopts the process. [Toolkit design](../../strategy/crm-toolkit-design.md) · [Pilot guide](../../pilot/README.md)

| Requirement | Proposed scope | Assumption to verify with the company |
| --- | --- | --- |
| CRM-R01 | Follow up after completed installations and repairs. Cover maintenance and future service needs in the lifecycle plan. | Staff can identify service completion and hand off follow-up. Confirm the current process, ownership and workload. Enquiry and quotation stages provide lifecycle context. |
| CRM-R02 | Record, triage, assign, escalate and resolve complaints independently of the review process. | Staff can route unresolved and safety-related concerns to an accountable service owner. Confirm the escalation route and authority. |
| CRM-R03 | Invite eligible customers to share voluntary, honest reviews after completed service. Check permission and opt-outs. Apply the same eligibility rules regardless of feedback or complaint status. | The company can confirm its official listing, profile owner, permitted channels and contact rules. |
| CRM-R04 | Supply reusable feedback and complaint forms, messages and registers with minimal fields. | Staff can use existing approved tools and maintain the records with manageable effort. Confirm required fields and who can see them. |
| CRM-R05 | Demonstrate follow-up completion, unresolved complaints, complaint resolution, feedback participation and invitation coverage using synthetic cases. | For any authorized live evaluation, agree on eligible cohorts, a comparable period, denominators and who will maintain the evidence. |
| CRM-R06 | Prepare an adoption guide and a company walkthrough for a manual workflow. | Confirm a sponsor, operating owner, training capacity, privacy controls and whether the company wants to adopt the process. |

Keep the toolkit independent of the website and inventory system. A customer database, CRM application, automated messaging, cloud deployment and integrations are outside this proposal. This draft draws on public sources and the team's internal reports. The demonstration uses synthetic records. Customer contact, live records, profile changes, public replies and live evaluation require company authorization.

## What the evidence supports

| Evidence and date | Status | Use and limitation |
| --- | --- | --- |
| Google Maps observation dated 24 November 2026, recorded in the team's internal analysis. [Dehiwala listing](https://www.google.com/maps/search/?api=1&query=Shutter%202000%20Plus%20Dehiwala&query_place_id=ChIJjRpPlChb4joRS8M31wRj-To) | Historical public observation recorded by the team | The observation prompted a closer look at service and feedback practices. The live Maps rating and count could not be independently checked for this draft. The aggregate can change and excludes customers who never reviewed. The company's verification copy retains the historical figures and source locators. |
| Company homepage and contact page, checked 6 December 2026. [Homepage](https://www.shutter2000.com/) · [Contact page](https://www.shutter2000.com/contact-roller-door-repair-and-services) | Public company-published material | The site advertises repair support and publishes selected positive testimonials. Dates and a sampling method are absent from the visible testimonials. The contact page helps match the Dehiwala listing. These sources support exploring repair follow-up and supply limited evidence about service quality or review participation. |
| Team's internal strategic report, reviewed 6 December 2026 | Team proposal | Describes a lightweight workflow covering follow-up, service recovery and neutral review invitations. Company roles, timing, current practices and adoption remain open. |
| Synthetic toolkit fixtures, with a fixed cutoff of 30 November 2026. [Sample data](../../pilot/sample-data/README.md) | Demonstration evidence | Fictional cases exercise eligibility, complaints and metric calculations. The figures provide a reproducible demo. A company baseline and any operational outcomes need separate evidence. |

Satisfied customers may be underrepresented in the public reviews. Voluntary participation, variation in service quality or communication, differing expectations, and the selection of website testimonials could each contribute to the observed contrast. Treat the absence of a systematic follow-up process as another unverified assumption. Respect reports of negative experiences and use them to inform service questions without treating individual allegations as independently verified. General research on review self-selection supports caution about representativeness. [Review self-selection study](https://business.columbia.edu/faculty/research/polarity-online-reviews-prevalence-drivers-and-implications)

The CRM-001 assignee maintains the evidence record. For any future public snapshot, record the matched listing URL or ID, observation date and time zone, displayed aggregate and count, capture method, scope, limitation and evidence owner. Retain any authorized source capture in restricted storage and use only aggregate observations in Git. Any later company evaluation should record the eligible group, invitation and response coverage, review period, and possible sources of bias. Invitation counts measure outreach coverage. Published reviews, customer satisfaction and changes attributable to the toolkit require separate evidence.

### Evidence verification record (CRM-001)

| Check | Status | Required record |
| --- | --- | --- |
| Hypothesis vs. cause boundary | Confirmed in draft | Satisfied-customer underrepresentation is documented strictly as a hypothesis with alternative explanations; no rating-improvement claims. |
| Data and outreach guard | Confirmed in draft | No customer PII, raw transcripts, credentials, or live outreach are included in Git; demonstration uses synthetic fixtures only. |
| Restricted historical capture | Pending verification | Confirm the 24 November 2026 Dehiwala Google Maps figures and source locators are retained in company-approved restricted storage. |
| Public snapshot re-check (if updated) | Pending verification | Record matched listing URL/place ID, observation date and time zone, displayed aggregate and count, capture method, scope, limitation, and evidence owner. |

## Decisions for company verification

All four decisions are pending. Role labels describe proposed responsibilities for the walkthrough.

| Decision | Proposed company reviewer | Confirmation to record |
| --- | --- | --- |
| CRM-D01 — Workflow ownership and timing | Service lead | Confirm the actual installation and repair handoffs, responsible role and backup, follow-up windows, urgent escalation route and who can close a complaint. |
| CRM-D02 — Contact and listing permissions | Customer contact owner and Google Business Profile owner | Confirm the permitted purpose and channel for each message type, how permission and opt-outs are recorded and checked, and who approves copy, the official review link and public replies. An opt-out stops optional outreach. Complaint recovery continues through an authorized route. |
| CRM-D03 — Data handling | Company data owner and whoever is responsible for privacy | Confirm applicable privacy requirements and lawful grounds, notice, minimum fields, approved storage and access, retention and deletion, recovery and incident responsibilities. Review any proposed vendor or transfer before approving it. |
| CRM-D04 — Tool choice and adoption | Company sponsor and service lead | Confirm whether a manual spreadsheet workflow fits staff capacity, who maintains it, and whether to defer, request revisions or authorize a limited pilot. If a pilot is authorized, agree its owner, duration, success criteria and stop conditions. Consider automation only after a demonstrated need. |

Keep review requests neutral and voluntary. Exclude incentives, pressure, rating targets, quotas for soliciting reviews, and requests to revise or remove honest feedback. Address service concerns independently and protect private details in public replies. Recheck the data protection authority's current texts and commencement orders before any authorized live processing. [Google Maps contribution policy](https://support.google.com/contributionpolicy/answer/7400114) · [Google Business Profile review guidance](https://support.google.com/business/answer/3474122?hl=en) · [Sri Lanka Data Protection Authority](https://www.dpa.gov.lk/Background)

### Verification decision log

Complete this table during the [company walkthrough](../handover/company-walkthrough.md) before closing CRM-001 (tracked in [GitHub issue #1](https://github.com/shutter2000-digital/customer-relationship-management/issues/1)).

| Decision | Status | Decision date | Accountable role | Outcome | Approved scope and conditions |
| --- | --- | --- | --- | --- | --- |
| CRM-D01 — Workflow ownership and timing | Pending | TBD | Service lead (proposed) | Pending company review | TBD |
| CRM-D02 — Contact and listing permissions | Pending | TBD | Contact & GBP owner (proposed) | Pending company review | TBD |
| CRM-D03 — Data handling | Pending | TBD | Data / privacy owner (proposed) | Pending company review | TBD |
| CRM-D04 — Tool choice and adoption | Pending | TBD | Company sponsor & service lead (proposed) | Pending company review | TBD |

Record each company decision with its date, accountable role, outcome, approved scope and any conditions. Keep restricted evidence in company-approved storage. Bring open operational questions to the walkthrough. CRM-001 stays open for company scope, restricted historical evidence verification, and M1 PR review. CRM-005 can reference the technical foundation, with full acceptance dependent on CRM-001. [Foundation decision](../decisions/001-synthetic-register-foundation.md) · [Development backlog](development-backlog.md)
