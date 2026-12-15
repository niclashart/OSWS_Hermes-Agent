---
id: arxiv-2611.15538
title: "Faithful in Steps: Improving Generalization and Citation in RAG via Query Decomposition"
authors: [QDRAG authors]
year: 2026
score: 7
rubric: {A: 2, B: 2, C: 1, D: 1, E: 1}
axis: [Query-Transformation]
status: fit
gap: query-decomposition
screened: 2026-11-13
source: https://arxiv.org/abs/2611.15538
pdf: 
summary: https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2611.15538/summary.md
tags: [rag-radar, Query-Transformation]
---
# Faithful in Steps: Improving Generalization and Citation in RAG via Query Decomposition

**Axis:** [[Query-Transformation]] · **Score:** 7/10 · [arxiv.org](https://arxiv.org/abs/2611.15538)

## Core idea
Decomposes multi-hop questions into atomic subquestions + reranker pruning for faithful citations.

## Results
> "significantly outperforms all the baselines on both in-domain and out-of-domain tests, even surpassing Gemini-Pro" (Abstract)

## Rubric
{A: 2, B: 2, C: 1, D: 1, E: 1} — see papers/arxiv-2611.15538/summary.md

## Relevance for RAG-NIMBF
See summary.md.

## Status log
- 2026-11-13 screened
- 2026-11-16 fit: not expressible -> proposals/arxiv-2611.15538/new-axis.md
- 2026-12-15 gap → [[query-decomposition]]
