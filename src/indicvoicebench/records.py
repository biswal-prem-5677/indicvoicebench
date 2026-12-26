"""Validation for the versioned JSONL evaluation-record format."""

from dataclasses import dataclass


@dataclass(frozen=True)
class EvaluationRecord:
    record_id: str
    language: str
    reference: str
    hypothesis: str
    dataset: str
    dataset_version: str


def validate_record(payload: dict[str, object]) -> EvaluationRecord:
    """Validate and construct a minimal evaluation record."""
    required = ("record_id", "language", "reference", "hypothesis", "dataset", "dataset_version")
    missing = [key for key in required if key not in payload]
    if missing:
        raise ValueError(f"missing required fields: {', '.join(missing)}")
    values: dict[str, str] = {}
    for key in required:
        value = payload[key]
        if not isinstance(value, str) or not value.strip():
            raise ValueError(f"{key} must be a non-empty string")
        values[key] = value
    return EvaluationRecord(**values)


class RecordIdTracker:
    """Track first-seen physical line numbers for record IDs in one input stream."""

    def __init__(self) -> None:
        self._first_seen_lines: dict[str, int] = {}

    def check(self, record_id: str, line_number: int) -> None:
        """Remember a validated ID or raise ValueError if it has already been seen."""
        first_seen = self._first_seen_lines.get(record_id)
        if first_seen is not None:
            raise ValueError(
                f"Line {line_number}: duplicate record_id {record_id!r} "
                f"(first seen on line {first_seen})"
            )
        self._first_seen_lines[record_id] = line_number
