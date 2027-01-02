"""Per-language WER and CER summaries over evaluation records."""

import math
from collections import defaultdict
from collections.abc import Iterable, Sequence
from dataclasses import dataclass

from indicvoicebench.metrics import Tokenizer, character_error_rate, word_error_rate
from indicvoicebench.records import EvaluationRecord


@dataclass(frozen=True)
class MetricConfig:
    """Scoring choices shared by every record in one report.

    The tokenizer has no default, so a report always names the one it used.
    It affects WER only.
    """

    tokenizer: Tokenizer
    tokenizer_name: str
    tokenizer_version: str
    normalization: str = "NFC"
    casefold: bool = False

    def __post_init__(self) -> None:
        for name in ("tokenizer_name", "tokenizer_version"):
            value = getattr(self, name)
            if not isinstance(value, str) or not value.strip():
                raise ValueError(f"{name} must be a non-empty string")


@dataclass(frozen=True)
class MetricSummary:
    """Mean over finite scores, with infinite scores counted separately."""

    mean: float | None
    finite: int
    infinite: int


@dataclass(frozen=True)
class LanguageSlice:
    language: str
    samples: int
    wer: MetricSummary
    cer: MetricSummary


@dataclass(frozen=True)
class LanguageReport:
    config: MetricConfig
    slices: tuple[LanguageSlice, ...]

    def to_dict(self) -> dict[str, object]:
        """Return values that can be written as strict JSON."""

        def summary(metric: MetricSummary) -> dict[str, object]:
            return {"mean": metric.mean, "finite": metric.finite, "infinite": metric.infinite}

        return {
            "config": {
                "tokenizer": {
                    "name": self.config.tokenizer_name,
                    "version": self.config.tokenizer_version,
                },
                "normalization": self.config.normalization,
                "casefold": self.config.casefold,
            },
            "languages": [
                {
                    "language": item.language,
                    "samples": item.samples,
                    "wer": summary(item.wer),
                    "cer": summary(item.cer),
                }
                for item in self.slices
            ],
        }


def _summarize(scores: Sequence[float]) -> MetricSummary:
    finite = [score for score in scores if math.isfinite(score)]
    mean = math.fsum(finite) / len(finite) if finite else None
    return MetricSummary(mean, len(finite), len(scores) - len(finite))


def aggregate_by_language(
    records: Iterable[EvaluationRecord],
    *,
    config: MetricConfig,
    languages: Iterable[str] = (),
) -> LanguageReport:
    """Score records with one config and summarize them by exact language value.

    Slices are sorted by language. A value in ``languages`` with no records gets
    a slice with zero samples and a mean of None, so missing data stays visible.
    """
    if isinstance(languages, str):
        raise TypeError("languages must be an iterable of strings, not a single string")
    wer: dict[str, list[float]] = defaultdict(list)
    cer: dict[str, list[float]] = defaultdict(list)
    for record in records:
        pair = (record.reference, record.hypothesis)
        options = {"normalization": config.normalization, "casefold": config.casefold}
        wer[record.language].append(word_error_rate(*pair, tokenizer=config.tokenizer, **options))
        cer[record.language].append(character_error_rate(*pair, **options))

    slices = tuple(
        LanguageSlice(
            language=language,
            samples=len(wer.get(language, ())),
            wer=_summarize(wer.get(language, ())),
            cer=_summarize(cer.get(language, ())),
        )
        for language in sorted(set(wer) | set(languages))
    )
    return LanguageReport(config=config, slices=slices)
