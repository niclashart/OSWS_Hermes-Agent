# 2611.39979 — TempoRAG: Adaptive Temporal Retrieval for Time-Sensitive QA

**Link:** https://arxiv.org/abs/2611.39979 · Published 2026-11-29 · License CC BY 4.0 · PDF in `papers/2611.39979/paper.pdf`

## Core idea
Standard RAG ranks passages by semantic similarity only. TempoRAG adds a temporal policy on top of one dense index: a two-head query router (retrieval necessity; current / historical / timeless), a date window whose width follows the question's time cue, a sufficiency loop, and date-aware sentence selection.

## Key results (verbatim)
> "beats it on 193 questions about six held-out entities (0.762 vs. 0.684, p=6.1e-5), and has a non-significant containment edge on 500 TimeQA questions (0.296 vs. 0.270, p=0.117), while clearly beating the decay ranker there (0.234, p=5.4e-4)" (Abstract / Sec. 6)
> "Ablations attribute most of the gains to the entity cut and the sentence selector; the sufficiency loop adds latency but no answers." (Abstract)

## Rubric (8/10)
- A 2 — new retrieval-technique family (temporal filtering/ranking + adaptive retrieve decision) not on the existing axis list.
- B 2 — multiple question sets (templated, held-out entities, TimeQA 500), strong baselines (no retrieval, standard RAG, fixed ±2-year filter, TempRALM-style decay), significance tests and ablations.
- C 1 — arXiv paper, no public code found; licenses of components unclear.
- D 2 — DeBERTa-v3 router + extractive reader, clearly consumer-GPU scale.
- E 1 — date-window filter / temporal router is not a RAG-NIMBF config key; needs a new retrieval adapter/component.

## Affected axis
New-Techniques (temporal retrieval policy: date windows + retrieval-necessity router).

## Source data (retrieved 2026-12-01)
Abstract and HTML (arxiv.org/html/2611.39979); no code repository found.
