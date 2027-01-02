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
- `records`: streaming JSONL input, typed record validation and duplicate ID tracking.
- `aggregation`: per-language sample counts and mean WER/CER under one metric configuration.
- `cli`: local text-pair scoring.

## Reading JSONL records

Pass an open UTF-8 text file or any iterable of text lines to `read_jsonl`.
It yields one `EvaluationRecord` at a time in input order.

```python
from indicvoicebench.records import read_jsonl

with open("synthetic.jsonl", encoding="utf-8") as lines:
    for record in read_jsonl(lines):
        print(record.record_id)
```

Each nonblank line must contain one JSON object. This synthetic example follows
the [record schema](record.schema.json).

```json
{"record_id":"s1","language":"hi","reference":"नमस्ते","hypothesis":"नमस्ते","dataset":"synthetic","dataset_version":"1","metadata":{"split":"test"}}
```

The reader uses `validate_record`, which requires all six string fields above to
be nonblank, including `reference` and `hypothesis`. It preserves text exactly
and ignores unknown fields. The published schema permits empty transcript
strings and disallows unknown fields.

Optional `metadata` must be a JSON object. The reader preserves it as a dictionary,
including an empty `{}`. If the field is absent, `record.metadata` is `None`.
Omit the field when serializing that case because JSON `null` is invalid.

Blank lines count toward physical line numbers, starting at 1. Iteration stops
at the first malformed JSON, non-object value, invalid record or duplicate ID
with a `ValueError` such as `Line 3: language must be a non-empty string`.
Earlier records have already been yielded.

Each stream has its own `RecordIdTracker`. It checks IDs for exact matches
after validation and before yielding. Memory grows with the number of unique
IDs. A duplicate reports both lines, for example
`Line 8: duplicate record_id 's1' (first seen on line 2)`.

## Extension principles

Language-aware tokenizers must be injectable and named/versioned in reports. Audio adapters should remain optional dependencies. Future agent evaluators should consume structured traces and define their scoring rubric before implementation.
