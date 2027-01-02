"""Named, versioned tokenizers for reproducible WER reports."""

from collections.abc import Mapping, Sequence
from dataclasses import dataclass, field
from types import MappingProxyType
from typing import Protocol


class Tokenizer(Protocol):
    """A tokenizer receives normalized text and returns ordered word tokens."""

    def __call__(self, text: str, /) -> Sequence[str]: ...


@dataclass(frozen=True)
class NamedTokenizer:
    name: str
    version: str
    tokenize: Tokenizer
    config: Mapping[str, str] = field(default_factory=dict)

    def __post_init__(self) -> None:
        for label in ("name", "version"):
            value = getattr(self, label)
            if not isinstance(value, str) or not value.strip():
                raise ValueError(f"tokenizer {label} must be a non-empty string")
        if not callable(self.tokenize):
            raise TypeError("tokenize must be callable")
        if not isinstance(self.config, Mapping) or not all(
            isinstance(k, str) and isinstance(v, str) for k, v in self.config.items()
        ):
            raise TypeError("tokenizer config must map strings to strings")
        object.__setattr__(self, "config", MappingProxyType(dict(self.config)))

    def __call__(self, text: str) -> Sequence[str]:
        # A bare string would silently score characters.
        tokens = self.tokenize(text)
        if (
            isinstance(tokens, (str, bytes))
            or not isinstance(tokens, Sequence)
            or not all(isinstance(token, str) for token in tokens)
        ):
            raise TypeError(f"tokenizer {self.name!r} must return a sequence of strings")
        return tokens


class TokenizerRegistry:
    """Each registry starts with the whitespace baseline and owns its registrations."""

    def __init__(self) -> None:
        self._entries: dict[str, NamedTokenizer] = {}
        self.register(NamedTokenizer("whitespace", "1", str.split))

    def register(self, tokenizer: NamedTokenizer) -> None:
        if tokenizer.name in self._entries:
            raise ValueError(f"tokenizer {tokenizer.name!r} is already registered")
        self._entries[tokenizer.name] = tokenizer

    def resolve(self, name: str) -> NamedTokenizer:
        try:
            return self._entries[name]
        except KeyError:
            raise ValueError(f"unknown tokenizer {name!r}") from None
