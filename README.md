# IndicVoiceBench

**A reproducible, model-agnostic evaluation toolkit for multilingual voice AI.**

IndicVoiceBench helps developers evaluate speech and conversational systems across Indian languages, code-switching, noisy audio, and multi-turn interactions. It starts with transparent, deterministic metrics and grows through community-reviewed datasets and adapters.

> **Status:** Early development. APIs and schemas may change before the first stable release. Do not use benchmark scores as evidence of clinical, legal, or other high-stakes suitability.

## Why this exists

Voice systems can look strong on a single language or clean benchmark and fail for real speakers, accents, mixed-language utterances, noisy environments, or conversational context. We want an open, reproducible way to expose those gaps.

## Current scope

- Word Error Rate (WER) and Character Error Rate (CER) for reference transcripts.
- Explicit Unicode normalization and tokenization choices.
- A versioned JSONL evaluation-record format.
- A small CLI for local, offline evaluation.
- Tests and documented extension points for future language, audio, and agent evaluators.

The initial release does **not** call external model APIs, upload audio, or require paid services.

## Quick start

Requires Python 3.10 or newer.

```bash
python -m venv .venv
# Linux/macOS
source .venv/bin/activate
# Windows PowerShell: .venv\Scripts\Activate.ps1
python -m pip install -e ".[dev]"
indicvoicebench score --reference "नमस्ते दुनिया" --hypothesis "नमस्ते दुनियाँ" --metric cer
```

Run tests:

```bash
python -m pytest
```

## Example: Python API

```python
from indicvoicebench.metrics import character_error_rate, word_error_rate

reference = "hello दुनिया"
hypothesis = "hello दुनियाँ"

print(word_error_rate(reference, hypothesis))
print(character_error_rate(reference, hypothesis))
```

Metrics return an error rate (0.0 is a perfect match; values can exceed 1.0).

## Repository map

- `src/indicvoicebench/metrics.py`: deterministic text metrics.
- `src/indicvoicebench/normalization.py`: explicit Unicode normalization.
- `src/indicvoicebench/records.py`: JSONL record validation.
- `src/indicvoicebench/aggregation.py`: per-language WER/CER reports.
- `docs/`: architecture, benchmark methodology, data governance.
- `tests/`: regression and edge-case tests.

## Principles

1. **Reproducibility:** document normalization, tokenization, dataset versions, and metric definitions.
2. **Language respect:** do not assume whitespace tokenization works for every script or language.
3. **Privacy by default:** no personal audio or transcripts without informed consent and a lawful basis.
4. **Dataset provenance:** every dataset must document license, source, collection method, consent, and limitations.
5. **No leaderboard theatre:** publish methodology and uncertainty, not just a single score.
6. **Accessible contribution:** small issues, clear tests, respectful review, and credit for all contributors.

## Contributing

We welcome code, tests, documentation, benchmark design, and careful dataset reviews. Start with [CONTRIBUTING.md](CONTRIBUTING.md), browse [good first issues](https://github.com/biswal-prem-5677/indicvoicebench/labels/good%20first%20issue), and read our [Code of Conduct](CODE_OF_CONDUCT.md).

Please do not upload private recordings, identifiable transcripts, credentials, or datasets whose license and consent are unclear.

## Roadmap

See [ROADMAP.md](ROADMAP.md). Planned areas include language-aware tokenization, ASR adapters, noisy-speech slices, conversational turn-taking, and agent task-completion evaluation. Features are added only with tests and documented methodology.

## Security

Please report vulnerabilities privately as described in [SECURITY.md](SECURITY.md). Do not publish exploitable details in an issue.

## License

MIT. See [LICENSE](LICENSE).
