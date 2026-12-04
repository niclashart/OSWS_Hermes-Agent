# A Multi-Layer Reference-Free Completeness Framework for Retrieval Tuning in ESG KPI Extraction

arXiv:2611.41053 · Score 7/10 · Axis: Evaluation

## Core idea
Reference-free configuration selection for extractive RAG: a multi-layer completeness metric (response-level, field-level for structured outputs, disclosure-conditional, plus a refusal taxonomy) used to compare chunk-size and top-k settings when no ground-truth answers exist, complemented by a bounded post-hoc multi-model audit.

## Results (verbatim quotes)
> "The results show that retrieval parameters materially affect completeness and cost, and that the proposed framework provides a practical way to compare configurations without annotated reference answers." (Abstract)
> "The framework measures output completeness rather than factual accuracy." (Abstract)

## Rubric
A 2 · B 1 · C 1 · D 2 · E 1 — a new evaluation/metric option; single ESG pipeline and corpus, no external baseline; no code mentioned; prompt/LLM-only pipeline; needs a new custom metric implementation.

## Relevance for RAG-NIMBF
Could plug in as a custom metric (`custom_metrics_enabled` + new completeness metric) or a RAGAS-style LLM-judge extension; a `reference_free_completeness` metric is not among supported custom metrics today → likely new-axis.md at fit check.

## Status log
- 2026-12-04 screened
