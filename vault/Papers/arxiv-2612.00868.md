---
id: arxiv-2612.00868
title: "Instinct-Reranker: From Ranking to Decisions in Retrieval"
authors: [Instinct team]
year: 2026
score: 7
rubric: {A: 2, B: 2, C: 2, D: 2, E: 1}
axis: [Reranking]
status: fit
gap: llm-reranker-cascade
screened: 2026-12-03
source: https://arxiv.org/abs/2612.00868
pdf: https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.00868/paper.pdf
summary: https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.00868/summary.md
tags: [rag-radar, Reranking]
---
# Instinct-Reranker

**Axis:** [[Reranking]] · **Score:** 7/10 · [arXiv](https://arxiv.org/abs/2612.00868) · [PDF](https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.00868/paper.pdf)

## Core idea
Pointwise rerankers (0.8B/2B/4B, on Hugging Face) with stable score levels across retrains, so P(yes) works both for ranking and as a decision threshold (keep/discard, answer triggering).

## Results
> "our 4B model outperforms open rerankers and matches or outperforms frontier decision models on tasks such as answer triggering, budget constraints, and decisions across broad retrieval tasks, while ranking at least as well." (Abstract)

## Rubric
A 2 · B 2 · C 2 · D 2 · E 1 — transformers P(yes) scoring, not `CrossEncoder`.

## Relevance for RAG-NIMBF
Needs a new reranker provider (task-instruction prompts); score-threshold context gating is a new config key.

## Status log
- 2026-12-03 screened
- 2026-12-07 fit-check: fit
- 2026-12-15 gap → [[llm-reranker-cascade]]
