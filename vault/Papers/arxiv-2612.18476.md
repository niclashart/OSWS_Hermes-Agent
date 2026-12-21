---
id: arxiv-2612.18476
title: "Lost in the Expansion: Anchor-Guided Tuning for Expansion-Robust LLM Reranking"
authors: [Jiacheng Zhu, Bing Li]
year: 2026
score: 8
rubric: {A: 2, B: 2, C: 1, D: 1, E: 1}
axis: [Reranking, New-Techniques]
status: fit
gap: llm-reranker-cascade
screened: 2026-12-14
source: https://arxiv.org/abs/2612.18476
pdf: https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.18476/paper.pdf
summary: https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.18476/summary.md
tags: [rag-radar, Reranking]
---
# Lost in the Expansion: Anchor-Guided Tuning for Expansion-Robust LLM Reranking

**Axis:** [[Reranking]] · **Score:** 8/10 · [arXiv](https://arxiv.org/abs/2612.18476) · [PDF](https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.18476/paper.pdf) · [Code](https://github.com/BdLI-group/AGLET)

## Core idea
Deeper candidate pools for generative listwise rerankers can lose evidence already found at shallow depth ("lost in the expansion"). AGLET tunes against a frozen shallow-pool anchor: rewards gains on expanded lists, penalizes evidence displacement; inference interface unchanged.

## Results
> "Across diverse generative listwise rerankers spanning 4B and 7B models, AGLET delivers consistent ranking improvements across all evaluated models" (Abstract)

## Rubric
A 2 · B 2 · C 1 · D 1 · E 1 — strong multi-model evidence; training objective is not a config value and LLM-listwise rerankers are a new provider in RAG-NIMBF.

## Relevance for RAG-NIMBF
Not expressible today: needs an LLM-listwise reranker provider + reranker candidate-depth axis → new-axis.md candidate.

## Status log
- 2026-12-14 screened
- 2026-12-14 impl-check: NIMBF partial, Blueprint not-applicable

- 2026-12-21 fit → [[llm-reranker-cascade]]
