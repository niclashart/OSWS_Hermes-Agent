---
id: arxiv-2611.41367
title: "Conflict-Aware Retrieval-Augmented Generation: Knowledge Conflict Detection, Reranking, and Adaptive Context Selection"
authors: [Conflict-aware RAG team]
year: 2026
score: 8
rubric: {A: 2, B: 2, C: 1, D: 2, E: 1}
axis: [New-Techniques, Reranking]
status: fit
gap: robustness-poisoning
screened: 2026-12-03
source: https://arxiv.org/abs/2611.41367
pdf: https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2611.41367/paper.pdf
summary: https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2611.41367/summary.md
tags: [rag-radar, New-Techniques]
---
# Conflict-Aware RAG

**Axis:** [[New-Techniques]] · **Score:** 8/10 · [arXiv](https://arxiv.org/abs/2611.41367) · [PDF](https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2611.41367/paper.pdf)

## Core idea
LLM-judge conflict detection at ingestion (chunk admission) and retrieval (warnings), pointwise vs listwise reranking, score-cliff rule for adaptive context length.

## Results
> "both rerankers raise nDCG@10 from 49.1 to 70.6 and are statistically indistinguishable" (Abstract)

> "the ingestion check cuts contaminated contexts from 85% to 18% of the affected questions, the list-wise reranker outperforms the cross-encoder by 11.6 points of answer accuracy" (Abstract)

## Rubric
A 2 · B 2 · C 1 · D 2 · E 1 — conflict admission + score-cliff truncation not NIMBF axes.

## Relevance for RAG-NIMBF
Reranking arm expressible (`reranker_models: [null, huggingface:BAAI/bge-reranker-v2-m3]`); conflict-detection stages need new components.

## Status log
- 2026-12-03 screened
- 2026-12-07 fit-check: fit
- 2026-12-09 impl-check: NIMBF partial, Blueprint missing
- 2026-12-15 gap → [[robustness-poisoning]]
