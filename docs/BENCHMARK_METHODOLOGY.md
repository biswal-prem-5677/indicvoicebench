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

## Per-language reports

`aggregate_by_language` scores validated records with one `MetricConfig` and returns a slice per language.

```python
from indicvoicebench.aggregation import MetricConfig, aggregate_by_language
from indicvoicebench.records import read_jsonl

config = MetricConfig(tokenizer=str.split, tokenizer_name="whitespace", tokenizer_version="1")
with open("examples/bn_en/records.jsonl", encoding="utf-8") as lines:
    report = aggregate_by_language(read_jsonl(lines), config=config, languages=["bn", "hi"])
print(report.to_dict())
```

Aggregation choices:

- **Mean:** each record counts equally, whatever its length. This is not corpus-level WER, which divides total edits by total reference tokens.
- **Empty references:** an empty reference with an empty hypothesis scores 0.0 and is averaged. With a non-empty hypothesis the score is infinite. Infinite scores are left out of the mean and counted in `infinite`, so always read the mean together with that count.
- **Empty groups:** a language named in `languages` with no records gets `samples` 0 and a mean of `None` (`null` in JSON). The mean is also `None` when every score is infinite.
- **Configuration:** one report uses one configuration, and the report includes it. The tokenizer must be named and versioned. Do not combine reports whose configurations differ.

Limitations:

- Languages are grouped by the exact `language` value, so `hi` and `hi-IN` are separate slices. A code-switched record counts only under its primary language.
- There is no overall mean, because it would depend on how many records each language has.
- The tokenizer name and version are supplied by the caller and are not checked against the function.
- Means carry no confidence interval. Small slices can be very noisy.
