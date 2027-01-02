import math

import pytest

from indicvoicebench.metrics import character_error_rate, word_error_rate


def test_identical_text_has_zero_error() -> None:
    assert word_error_rate("hello world", "hello world") == 0.0
    assert character_error_rate("नमस्ते", "नमस्ते") == 0.0


def test_word_error_rate_substitution_deletion_and_insertion() -> None:
    assert word_error_rate("a b c", "a x c") == pytest.approx(1 / 3)
    assert word_error_rate("a b c", "a c") == pytest.approx(1 / 3)
    assert word_error_rate("a b", "a b c") == pytest.approx(1 / 2)


def test_empty_reference_behavior_is_explicit() -> None:
    assert word_error_rate("", "") == 0.0
    assert math.isinf(word_error_rate("", "extra"))
    assert character_error_rate("", "") == 0.0
    assert math.isinf(character_error_rate("", "extra"))


def test_unicode_normalization_handles_canonical_equivalence() -> None:
    assert character_error_rate("café", "cafe\u0301") == 0.0


def test_casefold_is_opt_in() -> None:
    assert word_error_rate("Hello", "hello") == 1.0
    assert word_error_rate("Hello", "hello", casefold=True) == 0.0


def test_custom_tokenizer_can_be_supplied() -> None:
    def tokenizer(text: str) -> list[str]:
        return list(text.replace(" ", ""))

    assert word_error_rate("नमस्ते", "नमस्ते", tokenizer=tokenizer) == 0.0


def test_hindi_comma_changes_wer_only_with_custom_tokenization() -> None:
    reference, hypothesis = "नमस्ते, world", "नमस्ते world"
    assert word_error_rate(reference, hypothesis) == 0.5
    assert (
        word_error_rate(reference, hypothesis, tokenizer=lambda s: s.replace(",", "").split()) == 0
    )
