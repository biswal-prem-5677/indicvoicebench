# Contributing to IndicVoiceBench

Thank you for helping make multilingual voice evaluation more rigorous and inclusive.

## Before you start

- Read the README, architecture notes, and Code of Conduct.
- Search existing issues and pull requests before opening a new one.
- For substantial changes, open an issue or Discussion first to agree on scope.
- Never submit private recordings, personal data, secrets, or datasets with unclear rights.

## Development setup

Python 3.10+ is required.

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -e ".[dev]"
python -m pytest
ruff check .
ruff format --check .
```

On Windows PowerShell, activate with `.venv\Scripts\Activate.ps1`.

## Contribution workflow

1. Fork the repository and create a focused branch.
2. Keep changes small and explain the user or research problem.
3. Add tests for normal, boundary, and failure cases.
4. Run tests, lint, and formatting checks locally.
5. Update documentation and examples when behavior or schemas change.
6. Open a pull request using the template and link the related issue.
7. Respond constructively to review feedback.

## Quality bar

- Metrics must define normalization, tokenization, empty-input behavior, and aggregation.
- Never silently normalize away meaningful script distinctions.
- Avoid language-specific assumptions in generic code.
- Include deterministic tests; do not rely on network access in unit tests.
- Benchmark claims must identify dataset version, split, metric configuration, and limitations.
- Do not add dependencies without explaining why they are needed.

## Dataset and benchmark contributions

Every proposed dataset must include:
- Source and collection methodology.
- License and permission to redistribute.
- Consent and privacy review appropriate to the data.
- Language, dialect, script, domain, and recording-condition metadata where known.
- Known sampling biases and limitations.
- A reproducible version identifier and integrity checksum.

Synthetic data must be clearly labelled synthetic and must not be presented as real-world prevalence evidence.

## Commit and pull request guidance

Use clear commit messages such as `feat: add language-aware tokenizer interface` or `test: cover empty reference transcripts`. Credit collaborators accurately. Co-author trailers are appropriate only when both people made substantive contributions to that commit.

We aim to review contributions respectfully and explain requested changes.
