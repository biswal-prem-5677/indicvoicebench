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
