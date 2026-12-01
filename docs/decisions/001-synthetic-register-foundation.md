# Decision 001 — Versioned synthetic CSV registers

**Status** — Implemented for the technical foundation. CRM-001 company review remains open, and CRM-005 depends on that review.

Keep the validation and summary tooling offline and use CPython 3.14.10 with the standard library. Use ordered header-only CSV templates and separate synthetic fixtures. Opaque identifiers, enumerated fields, and fixed diagnostics keep row values out of reports and validation errors. Version the headers and measurement rules together.

For this foundation, apply current permission and opt-out flags as a supplied snapshot. A recorded invitation or completed follow-up requires permitted contact in that snapshot. Invitation eligibility is independent of ratings and complaint status. Use an inclusive cutoff for dated facts, and count a pending follow-up as overdue from the day after it was due. The [pilot guide](../../pilot/README.md) defines the columns and denominators.

Real ownership, follow-up windows, escalation rules, consent history, retention, evidence boundaries and adoption remain proposed. CRM-001 and the later lifecycle and handover issues carry those company decisions.
