# Benchmark methodology

A benchmark result is meaningful only when the evaluated data, preprocessing, metric, and aggregation are specified.

Every published result should report:

- Dataset name, immutable version, license, source, and split.
- Language, script, domain, dialect (when known), and collection conditions.
- Model and adapter version, decoding settings, and runtime environment.
- Text normalization form, case handling, tokenizer name/version, and metric implementation.
- Per-slice sample counts and aggregate method.
- Confidence intervals or uncertainty where appropriate.
- Exclusions, missing data, and known sampling bias.

WER is sensitive to tokenization. The default whitespace tokenizer is a convenience baseline, not a universal language-aware solution. CER in this release counts Unicode code points after normalization, not grapheme clusters. Do not compare scores produced with different preprocessing configurations as if they were directly equivalent.

## Recording a tokenizer in a WER report

Use the same registered tokenizer for both transcripts. For example, this
experiment ignores the ASCII comma in code-switched Hindi and English:

```python
from indicvoicebench import word_error_report
from indicvoicebench.tokenizers import NamedTokenizer, TokenizerRegistry

registry = TokenizerRegistry()
registry.register(
    NamedTokenizer(
        "ignore-comma",
        "1",
        lambda text: text.replace(",", "").split(),
        config={"removed": ","},
    )
)
report = word_error_report("नमस्ते, world", "नमस्ते world", tokenizer="ignore-comma", registry=registry)
```

The report records WER 0.0, the tokenizer name, version and declared configuration,
and the normalization and casefold settings. The default whitespace tokenizer scores
the same pair at 0.5. Give a changed implementation a new version and record any
settings affecting token boundaries as string key/value pairs. The existing
`word_error_rate` function also accepts a plain callable when only a score is needed.

If both token sequences are empty, the report records WER 0.0. If only the
reference is empty, it records positive infinity because the reference token count
is the denominator. Strict JSON has no representation for infinity. When exporting
such a report to JSON, choose an explicit encoding, for example a null score with
a separate reason field indicating an empty reference.
