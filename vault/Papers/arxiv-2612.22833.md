---
id: arxiv-2612.22833
title: "BlitzRank++ with Decision Models: Effective Reranking at Lower Cost"
authors: [Sahel Sharifymoghaddam, Jimmy Lin]
year: 2026
score: 8
rubric: {A: 2, B: 2, C: 1, D: 1, E: 1}
axis: [Reranking]
status: fit
gap: llm-reranker-cascade
screened: 2026-12-16
source: https://arxiv.org/abs/2612.22833
pdf: https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.22833/paper.pdf
summary: https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.22833/summary.md
tags: [rag-radar, Reranking]
---
# BlitzRank++ with Decision Models: Effective Reranking at Lower Cost

**Axis:** [[Reranking]] · **Score:** 8/10 · [arXiv](https://arxiv.org/abs/2612.22833) · [PDF](https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.22833/paper.pdf)

## Core idea
Decision models (option-probability LLMs) as zero-shot rerankers with BlitzRank++ adaptive scheduling beat hosted pointwise rerankers (Cohere Rerank 5 Pro, Voyage rerank-3) by +1.8/+0.6 nDCG@10 at ~55% of the API cost. Graded scoring beats yes/no and setwise; prompt formulation and window size move results up to 10.4 points.

## Results
> "the cheapest tested decision model, pplx-decider, exceeds Cohere Rerank 5 Pro and Voyage rerank-3 … by 1.8 and 0.6 points in four-benchmark average nDCG@10, respectively, at only 59% and 52% of their API cost" (Abstract)

## Rubric
A 2 · B 2 · C 1 · D 1 · E 1 — LLM reranking, hosted APIs, new provider needed.

## Relevance for RAG-NIMBF
LLM rerankers are "not expressible today"; needs an LLM-reranker provider (gap: `llm-reranking`).

## Status log
- 2026-12-16 screened

- 2026-12-21 fit → [[llm-reranker-cascade]]
