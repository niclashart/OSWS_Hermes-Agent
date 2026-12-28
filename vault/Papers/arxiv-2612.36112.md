---
id: arxiv-2612.36112
title: "Does Reinforcement-Learned Reasoning Make LLM Rerankers Generalise? A Reproducibility Study of Rank-R1"
authors: ["Anpu Li", "et al."]
year: 2026
score: 7
rubric: {A: 2, B: 2, C: 0, D: 2, E: 1}
axis: [Reranking]
status: fit
gap: llm-reranker-cascade
screened: 2026-12-24
source: https://arxiv.org/abs/2612.36112
pdf: https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.36112/paper.pdf
summary: https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.36112/summary.md
tags: [rag-radar, Reranking]
---
# Does Reinforcement-Learned Reasoning Make LLM Rerankers Generalise? A Reproducibility Study of Rank-R1

**Axis:** [[Reranking]] · **Score:** 7/10 · [arXiv](https://arxiv.org/abs/2612.36112) · [PDF](https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.36112/paper.pdf)

## Core idea
Reproduces Rank-R1 (GRPO-trained Setwise LLM reranker) on one 24 GB GPU and tests it on temporal (TEMPO) and conversational (RECOR) retrieval against SFT.

## Results
> "on BRIGHT the 14B GRPO model improves on SFT by .040 (reported: .038)" (Abstract)

> "Reasoning costs 16–24 times as many generated tokens" (Sec. 9)

> "shows no advantage over SFT except in RECOR's BRIGHT-derived domains" (Sec. 9)

## Rubric
A 2 · B 2 · C 0 · D 2 · E 1 — reasoning LLM reranker costs 16–24x tokens, no general gain

## Relevance for RAG-NIMBF
Reranking axis, LLM reranker gap.

## Status log
- 2026-12-24 screened
- 2026-12-28 fit → [[llm-reranker-cascade]]
