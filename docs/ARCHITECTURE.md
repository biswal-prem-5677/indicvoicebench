# Architecture

## Design goals

- Offline-first core with no network calls in metric execution.
- Model-agnostic interfaces: evaluators consume predictions and metadata, not a specific vendor SDK.
- Explicit preprocessing choices so scores are reproducible.
- Small stable data contracts with versioned schemas.

## Initial flow

1. A caller provides reference and hypothesis text.
2. A documented normalization function applies a selected Unicode form.
3. A metric tokenizes the normalized values.
4. Edit distance is computed deterministically.
5. The caller records metric configuration and dataset provenance with the result.

## Current modules

- `normalization`: Unicode normalization only; no implicit punctuation stripping.
- `metrics`: WER and code-point CER.
- `records`: minimal typed record validation.
- `cli`: local text-pair scoring.

## Extension principles

Language-aware tokenizers must be injectable and named/versioned in reports. Audio adapters should remain optional dependencies. Future agent evaluators should consume structured traces and define their scoring rubric before implementation.
