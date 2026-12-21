---
id: arxiv-2612.25077
title: "Query Likelihood, Three Decades Later"
authors: [Nour Jedidi, Sahel Sharifymoghaddam, Lingwei Gu, Jimmy Lin]
year: 2026
score: 7
rubric: {A: 2, B: 2, C: 1, D: 2, E: 1}
axis: [Reranking, Query-Transformation]
status: fit
gap: llm-reranker-cascade
screened: 2026-12-16
source: https://arxiv.org/abs/2612.25077
pdf: https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.25077/paper.pdf
summary: https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.25077/summary.md
tags: [rag-radar, Reranking, Query-Transformation]
---
# Query Likelihood, Three Decades Later (tQL)

**Axis:** [[Reranking]] · [[Query-Transformation]] · **Score:** 7/10 · [arXiv](https://arxiv.org/abs/2612.25077) · [PDF](https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.25077/paper.pdf)

## Core idea
tQL estimates Pr(Q|D) with a 0.6B decoder-only LM (sum of query-token log-probs given doc+prompt) as an unsupervised pointwise reranker and as the feedback-weighting component of RM1/RM3 pseudo-relevance feedback — boosting average nDCG@10 across all retriever/relevance-model combinations.

## Results
> "tQL substantially improves the estimation of relevance-based LMs … boosting average nDCG@10 across all four combinations of first-stage retriever (BM25 or QL) and relevance model (RM1 or RM3)." (Sec. 1)

## Rubric
A 2 · B 2 · C 1 · D 2 · E 1 — 0.6B consumer-GPU; log-prob reranking + PRF need new providers.

## Relevance for RAG-NIMBF
Not expressible: LLM log-prob reranking (new provider) and pseudo-relevance feedback (missing query-expansion axis; gaps `llm-reranking`, `pseudo-relevance-feedback`).

## Status log
- 2026-12-16 screened

- 2026-12-21 fit → [[llm-reranker-cascade]]
