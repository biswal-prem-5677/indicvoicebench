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
