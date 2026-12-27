import json
from dataclasses import asdict

import pytest

from indicvoicebench.records import EvaluationRecord, RecordIdTracker, read_jsonl, validate_record

VALID = {
    "record_id": "sample-001",
    "language": "hi",
    "reference": "नमस्ते",
    "hypothesis": "नमस्ते",
    "dataset": "synthetic-demo",
    "dataset_version": "1.0.0",
}
VALID_LINE = json.dumps(VALID, ensure_ascii=False)


def test_valid_record_is_constructed() -> None:
    assert validate_record(VALID) == EvaluationRecord(**VALID)


def test_metadata_distinguishes_records_with_the_same_required_fields() -> None:
    absent = validate_record(VALID)
    empty = validate_record({**VALID, "metadata": {}})
    populated = validate_record({**VALID, "metadata": {"split": "test"}})

    assert absent.metadata is None
    assert len({absent, empty, populated}) == 3


@pytest.mark.parametrize("metadata", [None, [], "test", 1, False])
def test_non_object_metadata_is_rejected(metadata: object) -> None:
    with pytest.raises(ValueError, match="^metadata must be an object$"):
        validate_record({**VALID, "metadata": metadata})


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


def test_read_jsonl_streams_unicode_records_and_skips_blank_lines() -> None:
    second = {**VALID, "record_id": "नमूना-002", "reference": "cafe\u0301"}
    lines = iter(["\n", VALID_LINE + "\n", " \t\n", json.dumps(second, ensure_ascii=False)])
    records = read_jsonl(lines)

    assert next(records) == EvaluationRecord(**VALID)
    assert next(lines) == " \t\n"
    assert list(records) == [EvaluationRecord(**second)]


@pytest.mark.parametrize("metadata", [{}, {"tags": ["नमूना", None], "audio": {"channels": 1}}])
def test_read_jsonl_round_trips_metadata(metadata: dict[str, object]) -> None:
    payload = {**VALID, "metadata": metadata}
    (record,) = read_jsonl([json.dumps(payload, ensure_ascii=False)])

    assert record.metadata == metadata
    assert json.loads(json.dumps(asdict(record))) == payload


@pytest.mark.parametrize(
    ("line", "message"),
    [
        ("{", "invalid JSON"),
        ('{"metadata": NaN}', "invalid JSON constant"),
        ("[]", "expected a JSON object"),
        ('{"record_id": "x"}', "missing required fields: language, reference"),
        (json.dumps({**VALID, "reference": " "}), "reference must be a non-empty string"),
        (json.dumps({**VALID, "language": 3}), "language must be a non-empty string"),
        (json.dumps({**VALID, "metadata": None}), "metadata must be an object"),
    ],
)
def test_read_jsonl_stops_at_first_invalid_line(line: str, message: str) -> None:
    lines = iter([VALID_LINE, " \t\n", line, "unread"])
    records = read_jsonl(lines)

    assert next(records) == EvaluationRecord(**VALID)
    with pytest.raises(ValueError, match=f"^Line 3: {message}"):
        next(records)
    assert next(lines) == "unread"


def test_read_jsonl_reports_both_physical_lines_for_duplicate_ids() -> None:
    records = read_jsonl(["\n", VALID_LINE, "\n", VALID_LINE])

    assert next(records) == EvaluationRecord(**VALID)
    with pytest.raises(ValueError) as error:
        next(records)
    assert str(error.value) == "Line 4: duplicate record_id 'sample-001' (first seen on line 2)"
