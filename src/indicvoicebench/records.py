"""Validation for the versioned JSONL evaluation-record format."""

import json
from collections.abc import Iterable, Iterator
from dataclasses import dataclass, field
from typing import NoReturn


@dataclass(frozen=True)
class EvaluationRecord:
    record_id: str
    language: str
    reference: str
    hypothesis: str
    dataset: str
    dataset_version: str
    metadata: dict[str, object] | None = field(default=None, hash=False)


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

    metadata = None
    if "metadata" in payload:
        metadata = payload["metadata"]
        if not isinstance(metadata, dict):
            raise ValueError("metadata must be an object")
    return EvaluationRecord(**values, metadata=metadata)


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


def _reject_constant(value: str) -> NoReturn:
    raise ValueError(f"invalid JSON constant {value}")


def read_jsonl(lines: Iterable[str]) -> Iterator[EvaluationRecord]:
    """Yield validated records from text lines, reporting the first error by physical line."""
    tracker = RecordIdTracker()
    for line_number, line in enumerate(lines, start=1):
        if not line.strip():
            continue
        try:
            payload = json.loads(line, parse_constant=_reject_constant)
            if not isinstance(payload, dict):
                raise ValueError("expected a JSON object")
            record = validate_record(payload)
        except json.JSONDecodeError as exc:
            raise ValueError(f"Line {line_number}: invalid JSON: {exc.msg}") from exc
        except ValueError as exc:
            raise ValueError(f"Line {line_number}: {exc}") from exc

        tracker.check(record.record_id, line_number)
        yield record
