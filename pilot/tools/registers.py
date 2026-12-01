"""Read and validate the four synthetic CRM registers."""

import csv
import re
from collections.abc import Container, Iterator
from dataclasses import dataclass
from datetime import date
from pathlib import Path


class ValidationError(ValueError):
    """A diagnostic safe to report without revealing input values."""


@dataclass(frozen=True)
class Case:
    case_id: str
    service_type: str
    completed_on: date | None
    contact_permission: bool
    opt_out: bool
    followup_due_on: date | None
    followup_completed_on: date | None

    @property
    def allows_contact(self) -> bool:
        return self.contact_permission and not self.opt_out


@dataclass(frozen=True)
class Complaint:
    complaint_id: str
    case_id: str
    opened_on: date
    priority: str
    status: str
    owner_role: str
    resolved_on: date | None


@dataclass(frozen=True)
class Feedback:
    feedback_id: str
    case_id: str
    received_on: date
    channel: str
    rating: int | None


@dataclass(frozen=True)
class ReviewRequest:
    request_id: str
    case_id: str
    requested_on: date
    channel: str


@dataclass(frozen=True)
class Registers:
    cases: dict[str, Case]
    complaints: list[Complaint]
    feedback: list[Feedback]
    review_requests: list[ReviewRequest]


_HEADERS = {
    "cases.csv": (
        "case_id", "service_type", "completed_on", "contact_permission", "opt_out",
        "followup_due_on", "followup_completed_on",
    ),
    "complaints.csv": (
        "complaint_id", "case_id", "opened_on", "priority", "status", "owner_role",
        "resolved_on",
    ),
    "feedback.csv": ("feedback_id", "case_id", "received_on", "channel", "rating"),
    "review_requests.csv": ("request_id", "case_id", "requested_on", "channel"),
}


def parse_date(value: str) -> date:
    """Parse a calendar date using the exact YYYY-MM-DD representation."""
    if not re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", value):
        raise ValueError("must use YYYY-MM-DD format")
    try:
        return date.fromisoformat(value)
    except ValueError:
        raise ValueError("must be a valid calendar date") from None


@dataclass(frozen=True)
class _Row:
    filename: str
    line: int
    fields: dict[str, str]

    def error(self, reason: str) -> ValidationError:
        return ValidationError(f"{self.filename}:{self.line}: {reason}")

    def identifier(self, column: str, prefix: str) -> str:
        value = self.fields[column]
        if not re.fullmatch(prefix + r"[0-9]{3,8}", value):
            raise self.error(f"{column} must be a synthetic identifier")
        return value

    def unique_id(self, column: str, prefix: str, seen: Container[str]) -> str:
        value = self.identifier(column, prefix)
        if value in seen:
            raise self.error(f"duplicate {column}")
        return value

    def choice(self, column: str, choices: tuple[str, ...]) -> str:
        value = self.fields[column]
        if value not in choices:
            raise self.error(f"{column} must be one of {', '.join(choices)}")
        return value

    def required_date(self, column: str) -> date:
        try:
            return parse_date(self.fields[column])
        except ValueError as error:
            raise self.error(f"{column} {error}") from None

    def optional_date(self, column: str) -> date | None:
        return self.required_date(column) if self.fields[column] else None


def _rows(data_dir: Path, filename: str) -> Iterator[_Row]:
    header = _HEADERS[filename]
    line = 1
    try:
        with (data_dir / filename).open(encoding="utf-8-sig", newline="") as stream:
            reader = csv.reader(stream, strict=True)
            if next(reader, None) != list(header):
                raise ValidationError(f"{filename}:1: header must match the register schema")
            line = reader.line_num + 1
            while (fields := next(reader, None)) is not None:
                if len(fields) != len(header):
                    raise ValidationError(f"{filename}:{line}: expected {len(header)} columns")
                yield _Row(filename, line, dict(zip(header, fields, strict=True)))
                line = reader.line_num + 1
    except csv.Error:
        raise ValidationError(f"{filename}:{line}: malformed CSV") from None
    except UnicodeError:
        raise ValidationError(f"{filename}: expected UTF-8 encoding") from None
    except OSError:
        raise ValidationError(f"{filename}: unable to read register") from None


def _known_case(row: _Row, cases: dict[str, Case]) -> Case:
    case_id = row.identifier("case_id", "SYN-C")
    try:
        return cases[case_id]
    except KeyError:
        raise row.error("case_id must reference a case in cases.csv") from None


def _load_cases(data_dir: Path) -> dict[str, Case]:
    cases: dict[str, Case] = {}
    for row in _rows(data_dir, "cases.csv"):
        case = Case(
            case_id=row.unique_id("case_id", "SYN-C", cases),
            service_type=row.choice("service_type", ("installation", "repair")),
            completed_on=row.optional_date("completed_on"),
            contact_permission=row.choice("contact_permission", ("yes", "no")) == "yes",
            opt_out=row.choice("opt_out", ("yes", "no")) == "yes",
            followup_due_on=row.optional_date("followup_due_on"),
            followup_completed_on=row.optional_date("followup_completed_on"),
        )
        followup_dates = (case.followup_due_on, case.followup_completed_on)
        if case.completed_on is None and any(followup_dates):
            raise row.error("follow-up dates require completed service")
        if case.completed_on is not None and any(
            value is not None and value < case.completed_on for value in followup_dates
        ):
            raise row.error("follow-up dates must be on or after completed_on")
        if case.followup_completed_on is not None:
            if case.followup_due_on is None:
                raise row.error("followup_completed_on requires followup_due_on")
            if not case.allows_contact:
                raise row.error("completed follow-up requires contact permission and no opt-out")
        cases[case.case_id] = case
    return cases


def _load_complaints(data_dir: Path, cases: dict[str, Case]) -> list[Complaint]:
    complaints: list[Complaint] = []
    seen: set[str] = set()
    for row in _rows(data_dir, "complaints.csv"):
        complaint = Complaint(
            complaint_id=row.unique_id("complaint_id", "SYN-CMP", seen),
            case_id=_known_case(row, cases).case_id,
            opened_on=row.required_date("opened_on"),
            priority=row.choice("priority", ("low", "medium", "high")),
            status=row.choice("status", ("open", "in_progress", "resolved", "escalated")),
            owner_role=row.choice("owner_role", ("service_coordinator", "service_supervisor")),
            resolved_on=row.optional_date("resolved_on"),
        )
        if (complaint.resolved_on is not None) != (complaint.status == "resolved"):
            raise row.error("resolved_on is required for resolved complaints and must be empty otherwise")
        if complaint.resolved_on is not None and complaint.resolved_on < complaint.opened_on:
            raise row.error("resolved_on must be on or after opened_on")
        seen.add(complaint.complaint_id)
        complaints.append(complaint)
    return complaints


def _load_feedback(data_dir: Path, cases: dict[str, Case]) -> list[Feedback]:
    feedback: list[Feedback] = []
    seen: set[str] = set()
    for row in _rows(data_dir, "feedback.csv"):
        entry = Feedback(
            feedback_id=row.unique_id("feedback_id", "SYN-F", seen),
            case_id=_known_case(row, cases).case_id,
            received_on=row.required_date("received_on"),
            channel=row.choice("channel", ("form", "phone", "in_person", "email")),
            rating=int(row.choice("rating", ("1", "2", "3", "4", "5"))) if row.fields["rating"] else None,
        )
        seen.add(entry.feedback_id)
        feedback.append(entry)
    return feedback


def _load_review_requests(data_dir: Path, cases: dict[str, Case]) -> list[ReviewRequest]:
    requests: list[ReviewRequest] = []
    seen: set[str] = set()
    invited_cases: set[str] = set()
    for row in _rows(data_dir, "review_requests.csv"):
        case = _known_case(row, cases)
        request = ReviewRequest(
            request_id=row.unique_id("request_id", "SYN-R", seen),
            case_id=case.case_id,
            requested_on=row.required_date("requested_on"),
            channel=row.choice("channel", ("email", "phone", "in_person", "message")),
        )
        if case.case_id in invited_cases:
            raise row.error("duplicate review invitation for case_id")
        if case.completed_on is None or request.requested_on < case.completed_on:
            raise row.error("requested_on requires service completed by that date")
        if not case.allows_contact:
            raise row.error("review invitation requires contact permission and no opt-out")
        seen.add(request.request_id)
        invited_cases.add(case.case_id)
        requests.append(request)
    return requests


def load_registers(data_dir: Path) -> Registers:
    """Read all registers and verify their relationships before reporting."""
    cases = _load_cases(data_dir)
    return Registers(
        cases=cases,
        complaints=_load_complaints(data_dir, cases),
        feedback=_load_feedback(data_dir, cases),
        review_requests=_load_review_requests(data_dir, cases),
    )
