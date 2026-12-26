import pytest

from indicvoicebench.records import EvaluationRecord, RecordIdTracker, validate_record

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


def test_unique_record_ids_return_none_and_are_matched_exactly() -> None:
    tracker = RecordIdTracker()

    for line_number, record_id in enumerate(("café", "Café", " café ", "cafe\u0301"), start=1):
        assert tracker.check(record_id, line_number) is None


def test_adjacent_duplicate_record_id_raises() -> None:
    tracker = RecordIdTracker()
    tracker.check("sample-001", 2)

    with pytest.raises(ValueError) as error:
        tracker.check("sample-001", 3)

    assert str(error.value) == "Line 3: duplicate record_id 'sample-001' (first seen on line 2)"


def test_distant_duplicate_preserves_physical_line_numbers() -> None:
    tracker = RecordIdTracker()
    tracker.check("sample-001", 2)
    tracker.check("sample-002", 4)
    tracker.check("sample-003", 7)

    with pytest.raises(ValueError) as error:
        tracker.check("sample-001", 12)

    assert str(error.value) == "Line 12: duplicate record_id 'sample-001' (first seen on line 2)"


def test_repeated_duplicates_keep_the_original_line() -> None:
    tracker = RecordIdTracker()
    tracker.check("sample-001", 2)

    for line_number in (8, 13):
        with pytest.raises(ValueError) as error:
            tracker.check("sample-001", line_number)

        assert str(error.value) == (
            f"Line {line_number}: duplicate record_id 'sample-001' (first seen on line 2)"
        )


def test_tracker_instances_do_not_share_state() -> None:
    first_tracker = RecordIdTracker()
    second_tracker = RecordIdTracker()

    assert first_tracker.check("sample-001", 2) is None
    assert second_tracker.check("sample-001", 7) is None


def test_duplicate_stops_consumption_of_validated_id_pairs() -> None:
    tracker = RecordIdTracker()
    pairs = (pair for pair in (("नमूना-001", 2), ("नमूना-001", 8), ("sample-002", 9)))

    with pytest.raises(ValueError) as error:
        for record_id, line_number in pairs:
            tracker.check(record_id, line_number)

    assert str(error.value) == "Line 8: duplicate record_id 'नमूना-001' (first seen on line 2)"
    assert next(pairs) == ("sample-002", 9)
