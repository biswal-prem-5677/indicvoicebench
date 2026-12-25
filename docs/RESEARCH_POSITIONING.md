# Research positioning and external review brief

## What IndicVoiceBench is today

IndicVoiceBench is an early-stage, model-agnostic Python toolkit for deterministic text-side evaluation: WER, CER, explicit normalization, JSONL evaluation records, validation, and an offline CLI. It does not currently provide a production ASR benchmark, curated audio corpus, model leaderboard, or a complete voice-agent evaluation suite.

## Why a focused contribution can matter

Indic speech evaluation is not a single problem. Script and tokenization choices, code-switching, recording conditions, domain mismatch, speaker overlap, context use, and conversational behavior can change what a score means. A useful toolkit must make these choices explicit and make results reproducible rather than hiding them behind one aggregate number.

## Existing work to learn from

These projects and research directions are adjacent work, not competitors to dismiss:
- [AI4Bharat](https://github.com/AI4Bharat) maintains major open Indic-language datasets, models, and tooling. We should reuse compatible public conventions and avoid duplicating data infrastructure.
- [IndicVoices](https://huggingface.co/datasets/ai4bharat/IndicVoices) documents a large multilingual speech resource and its provenance. Any future integration must respect its access conditions, license, and citation requirements.
- [IndicContextEval (Interspeech 2026)](https://www.isca-archive.org/interspeech_2026/joshi26_interspeech.pdf) studies contextual information use in audio LLMs across Indic languages. Any IndicVoiceBench work here must define a distinct, complementary contribution.
- [Indic DiarBench (Interspeech 2026)](https://www.isca-archive.org/interspeech_2026/mehendale26_interspeech.pdf) addresses joint diarization and ASR across Indian languages. We should not claim to provide diarization benchmarking without implementing and validating it.
- [Vistaar research overview at IIT Madras](https://www.cse.iitm.ac.in/spotlight.php?highlight=180) highlights the limitations of single-benchmark ASR evaluation and the value of broad, diverse benchmark suites.
- [WILDRE 2026](https://aclanthology.org/events/wildre-2026/) includes community-driven, culturally grounded speech-resource work. It is a relevant venue for learning about data governance and low-resource evaluation.

## Proposed contribution boundary

IndicVoiceBench should focus on the evaluation layer and interoperability:
1. Precisely specified, script-aware text metrics and aggregation.
2. Versioned, validated evaluation records and benchmark manifests.
3. Reproducible result reports with language/condition slices and uncertainty.
4. Optional adapters that normalize outputs from external ASR or voice-agent systems into a common record format.
5. Later, carefully specified conversational traces and human-evaluation protocols.

The project should not collect or redistribute speech data by default. Dataset integrations should point to authoritative sources and document access and licensing conditions.

## Questions for external reviewers

We welcome critical feedback on:
- Which normalization and tokenization decisions must be explicit for fair cross-script WER/CER?
- Which existing Indic ASR benchmark formats should an adapter support first?
- What minimum provenance is required to reproduce a result across model and dataset versions?
- Which conversational voice-agent behaviors have reliable, operationalizable evaluation definitions?
- Where would this toolkit duplicate existing work, and what should it deliberately not build?

## How to engage

Please open a GitHub Discussion for broad design feedback or a focused issue for a concrete implementation proposal. Cite relevant work and include examples. We will revise scope based on evidence and community review; no affiliation or endorsement is implied by listing related work.