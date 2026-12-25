import pytest

from indicvoicebench.records import EvaluationRecord, validate_record

VALID = {
    "record_id": "sample-001",
    "language": "hi",
    "reference": "नमस्ते",
    "hypothesis": "नमस्ते",
    "dataset": "synthetic-demo",
    "dataset_version": "1.0.0",
}


def test_valid_record_is_constructed() -> None:
    assert validate_record(VALID) == EvaluationRecord(**VALID)


def test_missing_fields_are_reported() -> None:
    with pytest.raises(ValueError, match="missing required fields"):
        validate_record({"record_id": "x"})


def test_empty_or_non_string_fields_are_rejected() -> None:
    for value in ("", "  ", None, 3):
        with pytest.raises(ValueError):
            validate_record({**VALID, "language": value})
