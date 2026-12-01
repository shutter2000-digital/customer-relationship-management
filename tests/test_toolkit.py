"""Exercise the offline toolkit against synthetic registers through its CLI."""

import csv
import subprocess
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory


ROOT = Path(__file__).resolve().parents[1]
TOOLKIT = ROOT / "pilot" / "tools" / "toolkit.py"
FIXTURES = ROOT / "pilot" / "sample-data"
TEMPLATES = ROOT / "templates" / "tracking"
CUTOFF = "2026-11-30"

HEADERS = {
    "cases.csv": (
        "case_id", "service_type", "completed_on", "contact_permission",
        "opt_out", "followup_due_on", "followup_completed_on",
    ),
    "complaints.csv": (
        "complaint_id", "case_id", "opened_on", "priority", "status",
        "owner_role", "resolved_on",
    ),
    "feedback.csv": ("feedback_id", "case_id", "received_on", "channel", "rating"),
    "review_requests.csv": ("request_id", "case_id", "requested_on", "channel"),
}

COMPLETED_CASE = ("SYN-C001", "installation", "2026-11-10", "yes", "no", "", "")
EXPECTED_FIXTURE_SUMMARY = """\
Synthetic CRM summary (as of 2026-11-30)
Contact eligibility uses the supplied snapshot.
Eligible completed cases: 5
Follow-up completion: 2/4 (50.0%)
Overdue follow-ups: 2
Complaint resolution: 1/4 (25.0%)
Unresolved complaints: 3
Review invitation coverage: 3/5 (60.0%)
Feedback response: 3/5 (60.0%)
"""


class ToolkitTests(unittest.TestCase):
    def setUp(self):
        workspace = TemporaryDirectory()
        self.addCleanup(workspace.cleanup)
        self.data_dir = Path(workspace.name)
        for register in HEADERS:
            self.write_register(register, [])

    def write_register(self, register, rows, *, encoding="utf-8"):
        with (self.data_dir / register).open("w", encoding=encoding, newline="") as file:
            writer = csv.writer(file)
            writer.writerow(HEADERS[register])
            writer.writerows(rows)

    def run_tool(self, command, *, data_dir=None, as_of=None):
        directory = self.data_dir if data_dir is None else data_dir
        args = [sys.executable, str(TOOLKIT), command, "--data-dir", str(directory)]
        if as_of is not None:
            args.extend(["--as-of", as_of])
        return subprocess.run(args, cwd=ROOT, capture_output=True, text=True, timeout=15)

    def assert_invalid_register(self, register, *, forbidden=()):
        validation = self.run_tool("validate")
        self.assertNotEqual(validation.returncode, 0, validation.stdout)
        self.assertIn(register, validation.stderr)
        output = validation.stdout + validation.stderr
        self.assertNotRegex(output, r"\bSYN-(?:CMP|C|F|R)[0-9]+")
        for value in (str(self.data_dir), "Traceback", *forbidden):
            self.assertNotIn(value, output)
        return validation.stderr

    def summary(self, *, data_dir=None, as_of=CUTOFF):
        result = self.run_tool("summary", data_dir=data_dir, as_of=as_of)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stderr, "")
        return result.stdout

    def test_committed_templates_have_only_the_ordered_headers(self):
        for register, header in HEADERS.items():
            with self.subTest(register=register):
                with (TEMPLATES / register).open(encoding="utf-8-sig", newline="") as file:
                    self.assertEqual(list(csv.reader(file)), [list(header)])

    def test_bundled_fixtures_validate_and_summary_is_deterministic(self):
        validation = self.run_tool("validate", data_dir=FIXTURES)
        self.assertEqual(validation.returncode, 0, validation.stderr)
        self.assertEqual(validation.stdout, "Synthetic CRM registers are valid.\n")
        self.assertEqual(validation.stderr, "")
        self.assertEqual(self.summary(data_dir=FIXTURES), EXPECTED_FIXTURE_SUMMARY)
        self.assertEqual(self.summary(data_dir=FIXTURES), EXPECTED_FIXTURE_SUMMARY)

    def test_empty_registers_report_zero_counts_and_na_ratios(self):
        self.assertEqual(
            self.summary().splitlines(),
            [
                f"Synthetic CRM summary (as of {CUTOFF})",
                "Contact eligibility uses the supplied snapshot.",
                "Eligible completed cases: 0",
                "Follow-up completion: N/A",
                "Overdue follow-ups: 0",
                "Complaint resolution: N/A",
                "Unresolved complaints: 0",
                "Review invitation coverage: N/A",
                "Feedback response: N/A",
            ],
        )

    def test_follow_up_uses_cutoff_and_snapshot_permission(self):
        self.write_register(
            "cases.csv",
            [
                ("SYN-C001", "installation", CUTOFF, "yes", "no", CUTOFF, ""),
                ("SYN-C002", "repair", "2026-11-20", "yes", "no", "2026-11-28", "2026-12-02"),
                ("SYN-C003", "repair", "2026-11-21", "yes", "no", "", ""),
                ("SYN-C004", "installation", "2026-12-01", "yes", "no", "2026-12-02", ""),
                ("SYN-C005", "repair", "2026-11-20", "yes", "yes", "2026-11-26", ""),
                ("SYN-C006", "installation", "2026-11-20", "no", "no", "2026-11-24", ""),
                ("SYN-C007", "repair", "", "yes", "no", "", ""),
                ("SYN-C008", "repair", "2026-11-22", "yes", "no", "2026-11-29", CUTOFF),
            ],
            encoding="utf-8-sig",
        )
        lines = self.summary().splitlines()
        self.assertIn("Eligible completed cases: 4", lines)
        self.assertIn("Follow-up completion: 1/3 (33.3%)", lines)
        self.assertIn("Overdue follow-ups: 1", lines)

    def test_invitation_eligibility_ignores_sentiment_and_complaint_status(self):
        self.write_register(
            "cases.csv",
            [
                COMPLETED_CASE,
                ("SYN-C002", "repair", "2026-11-10", "yes", "no", "", ""),
                ("SYN-C003", "installation", "2026-11-10", "yes", "yes", "", ""),
                ("SYN-C004", "repair", "2026-11-10", "yes", "no", "", ""),
                ("SYN-C005", "repair", "", "no", "no", "", ""),
            ],
        )
        self.write_register(
            "complaints.csv",
            [
                ("SYN-CMP001", "SYN-C001", CUTOFF, "high", "open", "service_supervisor", ""),
                ("SYN-CMP002", "SYN-C002", "2026-11-25", "low", "resolved", "service_coordinator", CUTOFF),
                ("SYN-CMP003", "SYN-C003", "2026-11-25", "high", "escalated", "service_supervisor", ""),
                ("SYN-CMP004", "SYN-C004", "2026-11-25", "medium", "resolved", "service_coordinator", "2026-12-01"),
                ("SYN-CMP005", "SYN-C005", "2026-11-25", "medium", "in_progress", "service_coordinator", ""),
                ("SYN-CMP006", "SYN-C002", "2026-12-01", "medium", "open", "service_coordinator", ""),
            ],
        )
        self.write_register(
            "feedback.csv",
            [
                ("SYN-F001", "SYN-C001", "2026-11-28", "form", "1"),
                ("SYN-F002", "SYN-C001", CUTOFF, "phone", "2"),
                ("SYN-F003", "SYN-C003", "2026-11-25", "in_person", "5"),
                ("SYN-F004", "SYN-C004", "2026-12-01", "email", "4"),
                ("SYN-F005", "SYN-C005", "2026-11-25", "phone", ""),
            ],
        )
        self.write_register(
            "review_requests.csv",
            [
                ("SYN-R001", "SYN-C001", CUTOFF, "phone"),
                ("SYN-R002", "SYN-C002", "2026-11-25", "email"),
                ("SYN-R003", "SYN-C004", "2026-12-01", "message"),
            ],
        )
        lines = self.summary().splitlines()
        self.assertIn("Review invitation coverage: 2/3 (66.7%)", lines)
        self.assertIn("Feedback response: 1/3 (33.3%)", lines)
        self.assertIn("Complaint resolution: 1/5 (20.0%)", lines)
        self.assertIn("Unresolved complaints: 4", lines)

    def test_bad_headers_and_malformed_csv_are_rejected(self):
        header = ",".join(HEADERS["cases.csv"])
        invalid = {
            "reordered_header": ",".join(reversed(HEADERS["cases.csv"])) + "\n",
            "unexpected_header": header + ",UNSAFE_HEADER_TOKEN\n",
            "unclosed_quote": header + '\n"SYN-C001,UNSAFE_CELL_TOKEN\n',
            "short_row": header + "\nSYN-C001,installation\n",
            "extra_field": header + "\n" + ",".join(COMPLETED_CASE) + ",UNSAFE_CELL_TOKEN\n",
        }
        for scenario, content in invalid.items():
            with self.subTest(scenario=scenario):
                (self.data_dir / "cases.csv").write_text(content, encoding="utf-8")
                message = self.assert_invalid_register(
                    "cases.csv", forbidden=("UNSAFE_HEADER_TOKEN", "UNSAFE_CELL_TOKEN"),
                )
                expected_line = 1 if scenario.endswith("_header") else 2
                self.assertIn(f"cases.csv:{expected_line}:", message)

    def test_missing_or_non_utf8_register_reports_a_safe_error(self):
        register = self.data_dir / "feedback.csv"
        register.unlink()
        self.assert_invalid_register("feedback.csv")
        register.write_bytes(b"\xffUNSAFE_TEXT_TOKEN")
        self.assert_invalid_register("feedback.csv", forbidden=("UNSAFE_TEXT_TOKEN",))

    def test_invalid_ids_flags_and_case_dates_are_rejected(self):
        invalid_columns = [
            (0, "UNSAFE_IDENTIFIER_TOKEN"),
            (0, "SYN-C000000000"),
            (1, "UNSAFE_SERVICE_TOKEN"),
            (2, "2026-02-30"),
            (2, "20261110"),
            (3, ""),
            (3, "true"),
            (4, ""),
            (4, "unknown"),
        ]
        for column, value in invalid_columns:
            with self.subTest(column=column, value=value):
                row = list(COMPLETED_CASE)
                row[column] = value
                self.write_register("cases.csv", [row])
                self.assert_invalid_register(
                    "cases.csv", forbidden=("UNSAFE_IDENTIFIER_TOKEN", "UNSAFE_SERVICE_TOKEN"),
                )

    def test_follow_up_requires_consistent_dates_and_contact_permission(self):
        cases = [
            ("", "yes", "no", "2026-11-20", ""),
            ("2026-11-10", "yes", "no", "2026-11-09", ""),
            ("2026-11-10", "yes", "no", "", "2026-11-20"),
            ("2026-11-10", "yes", "no", "2026-11-20", "2026-11-09"),
            ("2026-11-10", "no", "no", "2026-11-20", "2026-11-22"),
            ("2026-11-10", "yes", "yes", "2026-11-20", "2026-11-22"),
        ]
        for attributes in cases:
            with self.subTest(attributes=attributes):
                self.write_register("cases.csv", [("SYN-C001", "installation", *attributes)])
                self.assert_invalid_register("cases.csv")

    def test_duplicate_case_and_event_ids_are_rejected(self):
        self.write_register("cases.csv", [COMPLETED_CASE, COMPLETED_CASE])
        self.assert_invalid_register("cases.csv")
        self.write_register("cases.csv", [COMPLETED_CASE])
        feedback = ("SYN-F001", "SYN-C001", CUTOFF, "form", "2")
        self.write_register("feedback.csv", [feedback, feedback])
        self.assert_invalid_register("feedback.csv")

    def test_orphan_events_are_rejected(self):
        orphans = {
            "complaints.csv": ("SYN-CMP001", "SYN-C999", CUTOFF, "low", "open", "service_coordinator", ""),
            "feedback.csv": ("SYN-F001", "SYN-C999", CUTOFF, "form", "2"),
            "review_requests.csv": ("SYN-R001", "SYN-C999", CUTOFF, "email"),
        }
        self.write_register("cases.csv", [COMPLETED_CASE])
        for register, orphan in orphans.items():
            with self.subTest(register=register):
                self.write_register(register, [orphan])
                self.assert_invalid_register(register)
            self.write_register(register, [])

    def test_complaint_status_and_resolution_date_must_agree(self):
        self.write_register("cases.csv", [COMPLETED_CASE])
        for status, resolved_on in [
            ("UNSAFE_STATUS_TOKEN", ""),
            ("resolved", ""),
            ("resolved", "2026-11-29"),
            ("open", CUTOFF),
        ]:
            with self.subTest(status=status, resolved_on=resolved_on):
                self.write_register(
                    "complaints.csv",
                    [("SYN-CMP001", "SYN-C001", CUTOFF, "low", status, "service_coordinator", resolved_on)],
                )
                self.assert_invalid_register("complaints.csv", forbidden=("UNSAFE_STATUS_TOKEN",))

    def test_rating_outside_the_declared_scale_is_rejected(self):
        self.write_register("cases.csv", [COMPLETED_CASE])
        for rating in ["0", "6", "1.5"]:
            with self.subTest(rating=rating):
                self.write_register("feedback.csv", [("SYN-F001", "SYN-C001", CUTOFF, "form", rating)])
                self.assert_invalid_register("feedback.csv")

    def test_invitations_require_completed_service_and_allowed_contact(self):
        scenarios = [
            ("2026-11-10", "no", "no", CUTOFF),
            ("2026-11-10", "yes", "yes", CUTOFF),
            ("", "yes", "no", CUTOFF),
            ("2026-11-10", "yes", "no", "2026-11-09"),
        ]
        for completed_on, permission, opt_out, requested_on in scenarios:
            with self.subTest(completed_on=completed_on, permission=permission, opt_out=opt_out):
                self.write_register(
                    "cases.csv", [("SYN-C001", "installation", completed_on, permission, opt_out, "", "")],
                )
                self.write_register("review_requests.csv", [("SYN-R001", "SYN-C001", requested_on, "email")])
                self.assert_invalid_register("review_requests.csv")

    def test_distinct_request_ids_cannot_repeat_an_invitation_for_a_case(self):
        self.write_register("cases.csv", [COMPLETED_CASE])
        self.write_register(
            "review_requests.csv",
            [
                ("SYN-R001", "SYN-C001", "2026-11-29", "email"),
                ("SYN-R002", "SYN-C001", CUTOFF, "email"),
            ],
        )
        self.assert_invalid_register("review_requests.csv")

    def test_invalid_summary_cutoffs_fail_without_echoing_input(self):
        for cutoff in ["20261130", "2026-02-30", "UNSAFE_CUTOFF_TOKEN"]:
            with self.subTest(cutoff=cutoff):
                result = self.run_tool("summary", as_of=cutoff)
                self.assertNotEqual(result.returncode, 0, result.stdout)
                self.assertEqual(result.stdout, "")
                self.assertIn("--as-of", result.stderr)
                self.assertNotIn(cutoff, result.stderr)
