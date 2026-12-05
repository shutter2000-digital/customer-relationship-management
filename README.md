# Customer Relationship Management

Customer Relationship Excellence deliverable: an actionable CRM and reputation plan plus lightweight tools and a demonstrable pilot, not a full CRM SaaS application. Company adoption and any live customer contact are optional and subject to approval.

## Status

The foundation includes versioned CSV templates, validated synthetic registers, an offline Python CLI, and CI. The team proposal records the CRM-001 [scope and evidence boundaries](docs/planning/scope-and-evidence-boundaries.md) for company verification. Full foundation acceptance in CRM-005 also requires that review.

## Structure

| Path | Purpose |
| --- | --- |
| `templates/tracking/` | Four header-only CSV register templates |
| `pilot/sample-data/` | Matching synthetic fixtures |
| `pilot/tools/` | Offline CSV validation and aggregate summary |
| `tests/` | Standard-library unit and CLI tests |
| `strategy/`, `docs/` | Toolkit design, backlog and decisions |

## Getting started

Use **Python 3.14.10** from the repository root. The toolkit uses the Python standard library.

```sh
python --version
python -m unittest discover -s tests
python pilot/tools/toolkit.py validate --data-dir pilot/sample-data
python pilot/tools/toolkit.py summary --data-dir pilot/sample-data --as-of 2026-11-30
```

The summary goes to standard output and uses only synthetic aggregate figures. The pilot guide documents the schema, contact snapshot, date rules, expected output, and setup. The implementation decisions and backlog describe the company approval gates. [Pilot guide](pilot/README.md), [Decisions](docs/decisions/001-synthetic-register-foundation.md), [Backlog](docs/planning/development-backlog.md)

## Contributors and handover

Use the [toolkit handover and evidence guide](docs/handover/README.md) to find the workflows, templates, demo cases, test evidence and materials for company review. Track individual work through issues and reviewed PRs. Publication and licensing require company approval.
