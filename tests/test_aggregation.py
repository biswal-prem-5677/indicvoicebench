import json

import pytest

from indicvoicebench.aggregation import MetricConfig, MetricSummary, aggregate_by_language
from indicvoicebench.records import EvaluationRecord, read_jsonl

WHITESPACE = MetricConfig(tokenizer=str.split, tokenizer_name="whitespace", tokenizer_version="1")


def record(record_id: str, language: str, reference: str, hypothesis: str) -> EvaluationRecord:
    return EvaluationRecord(record_id, language, reference, hypothesis, "synthetic", "1")


MIXED = [
    record("1", "hi", "एक दो", "एक दो"),
    record("2", "en", "a b c d", "a b c x"),
    record("3", "hi", "एक दो", "एक"),
]


def test_mixed_languages_are_summarized_separately() -> None:
    report = aggregate_by_language(MIXED, config=WHITESPACE)

    english, hindi = report.slices
    assert (english.language, english.samples) == ("en", 1)
    assert english.wer.mean == pytest.approx(1 / 4)
    assert english.cer.mean == pytest.approx(1 / 7)
    assert (hindi.language, hindi.samples) == ("hi", 2)
    assert hindi.wer.mean == pytest.approx((0 + 1 / 2) / 2)
    assert hindi.cer.mean == pytest.approx((0 + 3 / 5) / 2)


def test_record_order_does_not_change_the_report() -> None:
    forward = aggregate_by_language(MIXED, config=WHITESPACE)

    assert aggregate_by_language(reversed(MIXED), config=WHITESPACE) == forward


def test_mean_weights_utterances_equally() -> None:
    records = [record("1", "en", "a", "x"), record("2", "en", "a b c d", "a b c d")]

    (english,) = aggregate_by_language(records, config=WHITESPACE).slices

    assert english.wer.mean == pytest.approx(0.5)


def test_infinite_scores_are_counted_but_not_averaged() -> None:
    records = [
        record("1", "en", "", "extra"),
        record("2", "en", "", ""),
        record("3", "en", "a b", "a x"),
    ]

    (english,) = aggregate_by_language(records, config=WHITESPACE).slices

    assert english.samples == 3
    assert english.wer == MetricSummary(mean=pytest.approx(0.25), finite=2, infinite=1)
    assert english.cer == MetricSummary(mean=pytest.approx(1 / 6), finite=2, infinite=1)


def test_language_with_only_infinite_scores_has_no_mean() -> None:
    report = aggregate_by_language([record("1", "en", "", "extra")], config=WHITESPACE)

    assert report.slices[0].wer == MetricSummary(mean=None, finite=0, infinite=1)


def test_requested_language_without_records_is_an_empty_slice() -> None:
    report = aggregate_by_language(MIXED, config=WHITESPACE, languages=["ta", "hi"])

    assert [(item.language, item.samples) for item in report.slices] == [
        ("en", 1),
        ("hi", 2),
        ("ta", 0),
    ]
    assert report.slices[2].wer == MetricSummary(mean=None, finite=0, infinite=0)


def test_no_records_gives_no_slices() -> None:
    assert aggregate_by_language([], config=WHITESPACE).slices == ()


def test_one_config_applies_to_every_record_and_is_reported() -> None:
    config = MetricConfig(
        tokenizer=lambda text: text.split("-"),
        tokenizer_name="hyphen",
        tokenizer_version="2",
        normalization="NFKC",
        casefold=True,
    )

    report = aggregate_by_language([record("1", "en", "A-b", "a-x")], config=config)

    assert report.slices[0].wer.mean == pytest.approx(0.5)
    assert report.slices[0].cer.mean == pytest.approx(1 / 3)
    assert report.to_dict()["config"] == {
        "tokenizer": {"name": "hyphen", "version": "2"},
        "normalization": "NFKC",
        "casefold": True,
    }


def test_report_is_strict_json_even_with_infinite_scores() -> None:
    report = aggregate_by_language(
        [record("1", "en", "", "extra")], config=WHITESPACE, languages=["hi"]
    )

    languages = json.loads(json.dumps(report.to_dict(), allow_nan=False))["languages"]

    assert languages[0]["wer"] == {"mean": None, "finite": 0, "infinite": 1}
    assert languages[1]["samples"] == 0


def test_accepts_records_from_the_jsonl_reader() -> None:
    line = json.dumps(
        {
            "record_id": "1",
            "language": "hi",
            "reference": "नमस्ते",
            "hypothesis": "नमस्ते",
            "dataset": "synthetic",
            "dataset_version": "1",
        }
    )

    report = aggregate_by_language(read_jsonl([line]), config=WHITESPACE)

    assert report.slices[0].wer.mean == 0.0


@pytest.mark.parametrize("field", ["tokenizer_name", "tokenizer_version"])
def test_unnamed_tokenizer_is_rejected(field: str) -> None:
    names = {"tokenizer_name": "whitespace", "tokenizer_version": "1", field: " "}

    with pytest.raises(ValueError, match=field):
        MetricConfig(tokenizer=str.split, **names)


def test_single_string_of_languages_is_rejected() -> None:
    with pytest.raises(TypeError, match="not a single string"):
        aggregate_by_language(MIXED, config=WHITESPACE, languages="hi")
