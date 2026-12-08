# CRM-005 foundation verification

**Verified 6 December 2026.** The technical checks passed on a fresh local clone of `abb8e5c2a58676501957d3b40e7a2a35b7812871`, the foundation merge commit. Full CRM-005 acceptance still requires company scope and evidence verification in CRM-001 and documented peer review. [CRM-005](https://github.com/shutter2000-digital/customer-relationship-management/issues/5) · [CRM-001](https://github.com/shutter2000-digital/customer-relationship-management/issues/1)

## Reproduce the technical checks

Clone the repository into a fresh directory, check out the stated commit, and run the following with CPython 3.14.10. The verification used a local clone, Windows and the repository's synthetic CSV fixtures. The check commands use only the standard library and local files.

```sh
git checkout --detach abb8e5c2a58676501957d3b40e7a2a35b7812871
git status --porcelain
python --version
python -m unittest discover -s tests
python pilot/tools/toolkit.py validate --data-dir pilot/sample-data
python pilot/tools/toolkit.py summary --data-dir pilot/sample-data --as-of 2026-11-30
```

| Check | Outcome |
| --- | --- |
| Clean checkout | `git status --porcelain` was empty before and after the checks. |
| Pinned interpreter | `Python 3.14.10`. |
| Unit and CLI tests | All 16 passed. The suite exercises malformed headers and CSV, duplicate identifiers, invalid values and dates, orphan references, contact permission and opt-out, cutoff handling and `N/A` with a zero denominator. |
| Synthetic fixture validation | Passed. The validator reported that the synthetic registers are valid. |
| Fixed-cutoff summary | Passed. Two consecutive runs produced identical output, matching the documented counts and ratios at the cutoff. [Expected summary](../README.md#summary-and-cutoff) |
| Historical GitHub CI | The merged foundation commit passed the hosted checks. [Foundation merge CI](https://github.com/shutter2000-digital/customer-relationship-management/actions/runs/46640755508) |

## Re-verification on `dev` (8 December 2026)

Re-verified on a fresh local clone of `a4b081692989d5f164ab4ae339c62e41fa253c7f` (`dev`) on Windows with CPython `3.14.10`:

- `git status --porcelain` remained empty before and after running the checks.
- `unittest discover -s tests`: all 16 tests passed (`12.600s`).
- `toolkit.py validate --data-dir pilot/sample-data`: passed (`Synthetic CRM registers are valid.`).
- `toolkit.py summary --data-dir pilot/sample-data --as-of 2026-11-30`: passed, matching the fixed-cutoff output.

The checks verify the supplied synthetic schema, eligibility and reporting logic. Real permission history, production controls, customer outcomes and company adoption remain outside this verification. [Foundation decision](../../docs/decisions/001-synthetic-register-foundation.md)
