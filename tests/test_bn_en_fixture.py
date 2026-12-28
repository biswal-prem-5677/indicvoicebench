import json
from pathlib import Path

import pytest

from indicvoicebench.records import validate_record

FIXTURE = Path(__file__).resolve().parents[1] / "examples" / "bn_en" / "records.jsonl"


def load_rows() -> list[dict[str, object]]:
    lines = FIXTURE.read_text(encoding="utf-8").splitlines()
    return [json.loads(line) for line in lines if line.strip()]


def test_bn_en_fixture_rows_are_valid_records() -> None:
    rows = load_rows()

    assert len(rows) == 5
    assert len({row["record_id"] for row in rows}) == len(rows)

    for row in rows:
        record = validate_record(row)
        assert record.language == "bn"
        assert record.dataset == "synthetic_bn_en_fixture"
        assert "source" not in row
        assert "romanized" not in row
        assert "english_gloss" not in row
        metadata = row["metadata"]
        assert isinstance(metadata, dict)
        assert record.metadata == metadata
        assert record.metadata["source"] == "synthetic"
        assert record.metadata["code_switch_languages"] == ["en"]
        assert record.metadata["linguistic_review"] == "pending"
        assert metadata["source"] == "synthetic"
        assert metadata["code_switch_languages"] == ["en"]
        assert metadata["linguistic_review"] == "pending"
        romanized = metadata["romanized"]
        assert isinstance(romanized, str) and romanized.strip()
        gloss = metadata["english_gloss"]
        assert isinstance(gloss, str) and gloss.strip()


def test_metadata_absent_and_empty_code_switch_languages_are_preserved() -> None:
    row = load_rows()[0]

    without_metadata = {key: value for key, value in row.items() if key != "metadata"}
    assert validate_record(without_metadata).metadata is None

    empty_languages = {**row, "metadata": {"code_switch_languages": []}}
    assert validate_record(empty_languages).metadata == {"code_switch_languages": []}

    absent_languages = {**row, "metadata": {"source": "synthetic"}}
    assert "code_switch_languages" not in validate_record(absent_languages).metadata
    assert validate_record({**row, "metadata": {}}).metadata == {}
    assert hash(validate_record(row)) == hash(validate_record(row))


def test_non_object_metadata_is_rejected() -> None:
    row = {**load_rows()[0], "metadata": "synthetic"}

    with pytest.raises(ValueError, match="metadata must be an object"):
        validate_record(row)
