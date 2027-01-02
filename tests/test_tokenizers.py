import math

import pytest

from indicvoicebench import word_error_report
from indicvoicebench.tokenizers import NamedTokenizer, TokenizerRegistry


def test_named_comma_tokenizer_and_report() -> None:
    reference, hypothesis = "नमस्ते, world", "नमस्ते world"
    registry = TokenizerRegistry()
    config = {"removed": ","}
    registry.register(NamedTokenizer("comma", "1.2", lambda s: s.replace(",", "").split(), config))
    config.clear()
    baseline = word_error_report(reference, hypothesis)
    assert baseline["wer"] == 0.5
    assert baseline["tokenizer"] == {"name": "whitespace", "version": "1", "config": {}}
    assert word_error_report(reference, hypothesis, registry=registry, tokenizer="comma") == {
        "wer": 0.0,
        "tokenizer": {"name": "comma", "version": "1.2", "config": {"removed": ","}},
        "normalization": "NFC",
        "casefold": False,
    }


def test_empty_and_unicode_inputs() -> None:
    assert word_error_report("", "")["wer"] == 0
    assert word_error_report("", "extra")["wer"] == math.inf
    report = word_error_report("CAFÉ दुनिया।", "cafe\u0301 दुनिया।", casefold=True)
    assert report["wer"] == 0
    assert report["casefold"] is True


def test_unknown_and_duplicate_names() -> None:
    registry = TokenizerRegistry()
    with pytest.raises(ValueError, match="already registered"):
        registry.register(NamedTokenizer("whitespace", "2", str.split))
    with pytest.raises(ValueError, match="unknown tokenizer"):
        word_error_report("a", "b", registry=registry, tokenizer="missing")


@pytest.mark.parametrize("output", ["abc", [1], None])
def test_invalid_token_sequences(output) -> None:
    registry = TokenizerRegistry()
    registry.register(NamedTokenizer("broken", "1", lambda _: output))
    with pytest.raises(TypeError, match="sequence of strings"):
        word_error_report("hi", "hi", registry=registry, tokenizer="broken")


def test_tokenizer_failure_surfaces() -> None:
    def broken(text: str) -> list[str]:
        raise RuntimeError("tokenizer unavailable")

    registry = TokenizerRegistry()
    registry.register(NamedTokenizer("broken", "1", broken))
    with pytest.raises(RuntimeError, match="tokenizer unavailable"):
        word_error_report("hi", "hi", tokenizer="broken", registry=registry)


def test_invalid_registration_metadata() -> None:
    with pytest.raises(ValueError, match="version"):
        NamedTokenizer("example", " ", str.split)
    with pytest.raises(TypeError, match="callable"):
        NamedTokenizer("example", "1", None)
