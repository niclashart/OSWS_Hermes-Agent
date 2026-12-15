---
id: arxiv-2611.16488
title: "Active Learning of Approximate LLM Ranking for Energy-Efficient Retrieval of Long Queries"
authors: [LAAM authors]
year: 2026
score: 7
rubric: {A: 2, B: 2, C: 1, D: 1, E: 1}
axis: [Query-Transformation]
status: fit
gap: llm-reranker-cascade
screened: 2026-11-13
source: https://arxiv.org/abs/2611.16488
pdf: 
summary: https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2611.16488/summary.md
tags: [rag-radar, Query-Transformation]
---
# Active Learning of Approximate LLM Ranking for Energy-Efficient Retrieval of Long Queries

**Axis:** [[Query-Transformation]] · **Score:** 7/10 · [arxiv.org](https://arxiv.org/abs/2611.16488)

## Core idea
Learned predictor actively trained with sparse LLM labels approximates LLM reranking at 3.3% of the energy.

## Results
> "LAAM achieves 87% of average P@10 achieved by DeepSeek's reranking (0.459 vs. 0.526), while requiring only 3.3% of the per-query energy consumption." (Abstract)

## Rubric
{A: 2, B: 2, C: 1, D: 1, E: 1} — see papers/arxiv-2611.16488/summary.md

## Relevance for RAG-NIMBF
See summary.md.

## Status log
- 2026-11-13 screened
- 2026-11-16 fit: not expressible -> proposals/arxiv-2611.16488/new-axis.md
- 2026-12-15 gap → [[llm-reranker-cascade]]
