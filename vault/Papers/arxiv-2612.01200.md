---
id: arxiv-2612.01200
title: "EGBO: Execution-Grounded Blueprint Optimization via Reinforcement Learning for RAG"
authors: [EGBO team]
year: 2026
score: 7
rubric: {A: 2, B: 2, C: 1, D: 2, E: 1}
axis: [New-Techniques, Prompting]
status: fit
gap: query-decomposition
screened: 2026-12-03
source: https://arxiv.org/abs/2612.01200
pdf: https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.01200/paper.pdf
summary: https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.01200/summary.md
tags: [rag-radar, New-Techniques]
---
# EGBO

**Axis:** [[New-Techniques]] · **Score:** 7/10 · [arXiv](https://arxiv.org/abs/2612.01200) · [PDF](https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.01200/paper.pdf)

## Core idea
RL-optimizes only a compact planner emitting structured reasoning blueprints; evidence and reasoner frozen; cached execution utilities as proxy reward (GRPO).

## Results
> "EGBO achieves the strongest aggregate performance among the evaluated RAG pipelines and improves macro-average EM and F1 over the strictly matched Base-GRPO control under both reasoners." (Abstract)

## Rubric
A 2 · B 2 · C 1 · D 2 · E 1 — trained planner between retrieval and generation.

## Relevance for RAG-NIMBF
Not expressible; blueprint planning is beyond static `prompt_templates`.

## Status log
- 2026-12-03 screened
- 2026-12-07 fit-check: fit
- 2026-12-15 gap → [[query-decomposition]]
