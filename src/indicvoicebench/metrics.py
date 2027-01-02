"""Deterministic text metrics with explicit tokenization behavior."""

from collections.abc import Sequence

from indicvoicebench.normalization import normalize_text
from indicvoicebench.tokenizers import Tokenizer, TokenizerRegistry


def _edit_distance(reference: Sequence[str], hypothesis: Sequence[str]) -> int:
    """Compute Levenshtein distance with O(min(n, m)) memory."""
    if len(reference) < len(hypothesis):
        reference, hypothesis = hypothesis, reference
    previous = list(range(len(hypothesis) + 1))
    for row, ref_token in enumerate(reference, start=1):
        current = [row]
        for column, hyp_token in enumerate(hypothesis, start=1):
            substitution = previous[column - 1] + (ref_token != hyp_token)
            insertion = current[column - 1] + 1
            deletion = previous[column] + 1
            current.append(min(substitution, insertion, deletion))
        previous = current
    return previous[-1]


def _whitespace_tokens(text: str) -> list[str]:
    return text.split()


def word_error_rate(
    reference: str,
    hypothesis: str,
    *,
    tokenizer: Tokenizer = _whitespace_tokens,
    normalization: str = "NFC",
    casefold: bool = False,
) -> float:
    """Return word error rate (S + D + I) / N.

    The default tokenizer splits on whitespace. For languages or tasks where that
    is inappropriate, pass an explicit language-aware tokenizer. Empty reference
    and empty hypothesis yields 0.0; a non-empty hypothesis against an empty
    reference yields infinity.
    """
    ref = tokenizer(normalize_text(reference, form=normalization, casefold=casefold))
    hyp = tokenizer(normalize_text(hypothesis, form=normalization, casefold=casefold))
    if not ref:
        return 0.0 if not hyp else float("inf")
    return _edit_distance(ref, hyp) / len(ref)


def character_error_rate(
    reference: str,
    hypothesis: str,
    *,
    normalization: str = "NFC",
    casefold: bool = False,
) -> float:
    """Return code-point CER (edit distance / reference code-point count).

    This is not grapheme-cluster CER. A grapheme-aware implementation is planned
    separately; callers should choose the metric appropriate to their script.
    """
    ref = list(normalize_text(reference, form=normalization, casefold=casefold))
    hyp = list(normalize_text(hypothesis, form=normalization, casefold=casefold))
    if not ref:
        return 0.0 if not hyp else float("inf")
    return _edit_distance(ref, hyp) / len(ref)


def word_error_report(
    reference: str,
    hypothesis: str,
    *,
    tokenizer: str = "whitespace",
    registry: TokenizerRegistry | None = None,
    normalization: str = "NFC",
    casefold: bool = False,
) -> dict[str, object]:
    """Score with a registered tokenizer and record the preprocessing used.

    WER is positive infinity when only the reference token sequence is empty.
    Callers writing strict JSON must handle that value before serialization.
    """
    selected = (registry if registry is not None else TokenizerRegistry()).resolve(tokenizer)
    score = word_error_rate(
        reference, hypothesis, tokenizer=selected, normalization=normalization, casefold=casefold
    )
    return {
        "wer": score,
        "normalization": normalization,
        "casefold": casefold,
        "tokenizer": {
            "name": selected.name,
            "version": selected.version,
            "config": dict(selected.config),
        },
    }
