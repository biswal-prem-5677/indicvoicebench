"""Explicit text normalization helpers."""

import unicodedata


def normalize_text(text: str, *, form: str = "NFC", casefold: bool = False) -> str:
    """Normalize Unicode text without removing punctuation or script distinctions."""
    if not isinstance(text, str):
        raise TypeError("text must be a string")
    if form not in {"NFC", "NFD", "NFKC", "NFKD"}:
        raise ValueError("form must be one of NFC, NFD, NFKC, or NFKD")
    normalized = unicodedata.normalize(form, text)
    return normalized.casefold() if casefold else normalized
