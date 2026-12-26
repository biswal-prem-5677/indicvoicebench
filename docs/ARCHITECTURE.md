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
- `records`: minimal typed record validation and duplicate ID tracking.
- `cli`: local text-pair scoring.

## Duplicate record IDs

Use one `RecordIdTracker` per JSONL input stream. Pass each validated record ID
and its physical line number from the caller:

```python
from indicvoicebench.records import RecordIdTracker

tracker = RecordIdTracker()
tracker.check("abc123", 2)  # Returns None.
# ValueError: Line 8: duplicate record_id 'abc123' (first seen on line 2)
tracker.check("abc123", 8)
```

IDs are matched exactly. The tracker raises immediately on a duplicate and
keeps the original line number. Memory grows with the number of unique IDs.

The JSONL reader tracked in [#2](https://github.com/biswal-prem-5677/indicvoicebench/issues/2)
should call `tracker.check(record.record_id, line_number)` after individual
record validation succeeds and before yielding the record. The reader supplies
physical line numbers and preserves its existing parsing and validation errors.

## Extension principles

Language-aware tokenizers must be injectable and named/versioned in reports. Audio adapters should remain optional dependencies. Future agent evaluators should consume structured traces and define their scoring rubric before implementation.
