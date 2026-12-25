# Roadmap

This roadmap is directional, not a promise of release dates. Work is accepted based on evidence, maintainability, and community review.

## v0.1 — Reliable text-metric foundation

- [x] Word Error Rate (WER)
- [x] Character Error Rate (CER)
- [x] Explicit Unicode normalization
- [x] JSONL evaluation-record validation
- [x] Offline CLI and deterministic tests
- [ ] First tagged release after external review

## v0.2 — Language-aware evaluation

- [ ] Pluggable tokenizers (including Indic language-aware segmentation)
- [ ] Grapheme-aware CER option with documented behavior
- [ ] Language and script metadata validation
- [ ] Evaluation summaries by language, dialect, and condition

## v0.3 — Speech-system adapters

- [ ] Adapter interface for ASR outputs
- [ ] Audio metadata and reproducible manifest support
- [ ] Noise, accent, and recording-condition slices
- [ ] Optional local-only audio evaluation examples

## v0.4 — Conversational voice agents

- [ ] Turn-taking and interruption metrics
- [ ] Context retention and task-completion evaluators
- [ ] Tool-call trace evaluation
- [ ] Human evaluation protocol and inter-rater guidance

## Governance and community

- [ ] Dataset review checklist and provenance registry
- [ ] Reproducible benchmark reports
- [ ] Contributor-maintained language packs
- [ ] Public design discussions before major API changes

## Non-goals

- Ranking models without publishing methodology.
- Collecting personal voice data by default.
- Treating one metric as a complete measure of language quality.
- Making clinical or other high-stakes suitability claims.
