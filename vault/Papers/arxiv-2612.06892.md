---
id: arxiv-2612.06892
title: "Reranking Misses the Bridge: Diagnosing Multi-Hop RAG Failures with Grounded-Bridge Reranking"
authors: [Jeewoo Yoon, Seong Choi, Jinyoung Han]
year: 2026
score: 8
rubric: {A: 2, B: 2, C: 2, D: 1, E: 1}
axis: [Reranking]
status: screened
screened: 2026-12-08
source: https://arxiv.org/abs/2612.06892
pdf: https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.06892/paper.pdf
summary: https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.06892/summary.md
tags: [rag-radar, Reranking]
---
# Reranking Misses the Bridge: Grounded-Bridge Reranking (GBR)

**Axis:** [[Reranking]] · **Score:** 8/10 · [arXiv](https://arxiv.org/abs/2612.06892) · [PDF](https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.06892/paper.pdf) · [Code](https://github.com/jeewooyoon-raondata/GBR-AAAI27)

## Core idea
Multi-hop rerankers fail because later-hop gold is relevant to a bridge entity, not the query ("query-invisible bridge"). GBR: training-free reranker — one LLM call recovers the bridge via a citation-backed reasoning chain, then an LLM-free named-entity-index stage grounds and promotes bridge gold.

## Results
> "GBR ranks first on recall@5 in every evaluated retriever x benchmark cell (by up to 15 points over no reranking ...) and is never significantly worse than any baseline on F1, while decoding 3.5x fewer tokens than listwise reranking." (Abstract)

## Rubric
A 2 · B 2 · C 2 · D 1 · E 1 — strong multi-benchmark evidence; LLM-based reranking = new provider in RAG-NIMBF.

## Relevance for RAG-NIMBF
Reranker slot is cross-encoder-only → new axis proposal (LLM reranking provider). Negative result useful: cross-encoder often underperforms no-rerank on multi-hop — testable via `reranker_models: null` on multihop datasets.

## Status log
- 2026-12-08 screened
