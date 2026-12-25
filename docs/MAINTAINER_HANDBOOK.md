# Maintainer handbook

This document defines the operating standard for maintaining IndicVoiceBench. Correctness, contributor trust, and reproducibility take priority over issue counts or activity metrics.

## Project scope

IndicVoiceBench is an evaluation toolkit, not a speech model, data-collection platform, or claim that one score captures language quality. The current core provides offline text-metric evaluation (WER/CER), explicit normalization, in-memory evaluation-record validation, and a CLI. A JSON Schema definition for evaluation records is present at `docs/record.schema.json`, and the roadmap marks record validation as implemented. The project does not yet provide a streaming JSONL reader/writer, an audio benchmark, or voice-agent evaluation. Those capabilities remain planned until implemented and tested.

## Issue intake and triage

Before opening an issue:
- Search open and closed issues and discussions for an existing proposal.
- State the user/research problem and why it matters.
- Identify the smallest useful scope and observable acceptance criteria.
- Include a minimal example, expected behavior, and actual behavior for bugs.
- For research proposals, cite prior work and explain what the project adds.

Maintainers should:
- Acknowledge new reports when practical, without promising a resolution date.
- Reproduce bugs before assigning priority.
- Ask for missing evidence rather than guessing.
- Close duplicates with a link to the canonical issue.
- Keep the good first issue label for bounded tasks with clear interfaces, test expectations, and low domain-specific setup.
- Use help wanted only when the task is sufficiently specified for an external contributor.
- Avoid creating issues solely to increase repository activity.

## Pull request review

For code, schema, or behavior changes, every non-trivial PR should:
- Link an issue or explain why an issue is unnecessary.
- Be narrow enough to review.
- Include relevant regression, boundary, and failure-path tests.
- Preserve offline deterministic unit tests where practical.
- Document behavior changes, metric definitions, normalization/tokenization choices, and compatibility implications.
- Include benchmark provenance when reporting results: dataset and split version, language/condition slices, metric configuration, environment, and limitations.

For documentation-only changes, reviewers should check technical accuracy, link validity, consistency with implemented behavior, clarity, and whether examples render correctly. A passing CI run is necessary where applicable but is not sufficient for approval.

Reviewers should evaluate correctness, reproducibility, privacy/licensing, API stability, maintainability, and test quality—not contributor popularity or affiliation.

## Dataset and privacy review

Do not accept audio, transcripts, or metadata unless provenance, license/permissions, consent basis, retention constraints, intended use, and redistribution rights are documented. Do not place private or identifiable recordings in Git history or issue attachments. Synthetic fixtures must be labeled synthetic and must not be used to claim real-world language or demographic coverage.

## Releases

Do not tag a stable release until:
- The public API and record schema are documented.
- Tests cover supported Python versions and key edge cases.
- Package artifacts install in a clean environment.
- The changelog describes user-visible changes and breaking changes.
- Benchmark claims can be independently reproduced.
- Known limitations and dataset licenses are visible.

Use semantic versioning once compatibility expectations are established. Do not imply that an unreleased roadmap item is available.

## Contributor experience and recognition

Be respectful, specific, and timely. Explain requested changes with a technical reason and a path to resolution. Credit substantive work accurately in release notes and contributor records. Never promise a merge, badge, recommendation, or public endorsement in exchange for work.

## Community engagement

Prefer targeted requests for critique over generic promotion. Ask domain experts to review a concrete methodology question, schema, or baseline plan. Disclose the project's early-development status and its limitations. Do not mass-tag researchers, imply endorsement, or claim partnerships without explicit permission.

## Maintenance transparency

Use GitHub Discussions for open-ended design questions and issues for actionable work. Keep roadmap status synchronized with merged, tested functionality. If maintainers cannot support a proposed area, say so clearly rather than leaving contributors with an implied commitment.
