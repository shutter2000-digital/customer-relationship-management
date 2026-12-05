# CI workflows

The foundation workflow runs on pull requests to `dev` or `main` and on pushes to either branch. It uses the exact Python version in `.python-version` to run unittest, validate the bundled registers, and print a synthetic summary at the fixed 2026-11-30 cutoff. The [pilot guide](../../pilot/README.md) provides the equivalent local commands.
