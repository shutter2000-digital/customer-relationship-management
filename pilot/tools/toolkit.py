"""Validate synthetic CRM registers and print a dated aggregate summary."""

import argparse
import sys
from datetime import date
from pathlib import Path

from registers import Registers, ValidationError, load_registers, parse_date


def cutoff_date(value: str) -> date:
    try:
        return parse_date(value)
    except ValueError:
        raise argparse.ArgumentTypeError("use a valid calendar date in YYYY-MM-DD format") from None


def by_cutoff(event_date: date | None, cutoff: date) -> bool:
    return event_date is not None and event_date <= cutoff


def ratio(count: int, total: int) -> str:
    if total == 0:
        return "N/A"
    return f"{count}/{total} ({count / total:.1%})"


def render_summary(registers: Registers, cutoff: date) -> str:
    eligible = {
        case_id: case
        for case_id, case in registers.cases.items()
        if case.allows_contact and by_cutoff(case.completed_on, cutoff)
    }

    due = followed_up = overdue = 0
    for case in eligible.values():
        due_on = case.followup_due_on
        if due_on is None or due_on > cutoff:
            continue
        due += 1
        if by_cutoff(case.followup_completed_on, cutoff):
            followed_up += 1
        elif due_on < cutoff:
            overdue += 1

    opened = [complaint for complaint in registers.complaints if complaint.opened_on <= cutoff]
    resolved = sum(by_cutoff(complaint.resolved_on, cutoff) for complaint in opened)
    invited = {
        request.case_id
        for request in registers.review_requests
        if request.case_id in eligible and request.requested_on <= cutoff
    }
    with_feedback = {
        feedback.case_id
        for feedback in registers.feedback
        if feedback.case_id in eligible and feedback.received_on <= cutoff
    }

    return "\n".join(
        [
            f"Synthetic CRM summary (as of {cutoff.isoformat()})",
            "Contact eligibility uses the supplied snapshot.",
            f"Eligible completed cases: {len(eligible)}",
            f"Follow-up completion: {ratio(followed_up, due)}",
            f"Overdue follow-ups: {overdue}",
            f"Complaint resolution: {ratio(resolved, len(opened))}",
            f"Unresolved complaints: {len(opened) - resolved}",
            f"Review invitation coverage: {ratio(len(invited), len(eligible))}",
            f"Feedback response: {ratio(len(with_feedback), len(eligible))}",
        ]
    )


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    validate = commands.add_parser("validate", help="validate all four synthetic CSV registers")
    summary = commands.add_parser("summary", help="validate and report synthetic aggregate metrics")
    for command in (validate, summary):
        command.add_argument("--data-dir", type=Path, required=True)
    summary.add_argument("--as-of", type=cutoff_date, required=True, metavar="YYYY-MM-DD")
    args = parser.parse_args()

    try:
        registers = load_registers(args.data_dir)
    except ValidationError as error:
        print(f"Validation failed: {error}", file=sys.stderr)
        return 1

    if args.command == "validate":
        print("Synthetic CRM registers are valid.")
    else:
        print(render_summary(registers, args.as_of))
    return 0


if __name__ == "__main__":
    sys.exit(main())
