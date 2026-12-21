---
id: arxiv-2612.26959
title: "Alambic: Open Medical Rerankers"
authors: [Tom Sounack, James Allan]
year: 2026
score: 9
rubric: {A: 2, B: 2, C: 2, D: 2, E: 2}
axis: [Reranking]
status: proposed
screened: 2026-12-17
source: https://arxiv.org/abs/2612.26959
pdf: https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.26959/paper.pdf
summary: https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.26959/summary.md
tags: [rag-radar, Reranking]
---
# Alambic: Open Medical Rerankers

**Axis:** [[Reranking]] · **Score:** 9/10 · [arXiv](https://arxiv.org/abs/2612.26959) · [PDF](https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.26959/paper.pdf)

## Core idea
Three open biomedical rerankers (68M/120M/310M, Apache 2.0) distilled from Qwen3-Reranker-4B on 257k training lists. Run on CPU; early exits cut layers with no quality loss (M delivered at layer 16/22).

## Results
> "the 120 M model outscores rerankers five to twelve times larger (43.6 against 41.5 for Qwen3-Reranker-0.6B on the HAKARI medical leaderboard)" (Abstract)
> "the 310 M model retains 93 % of the quality of its 4 B teacher with thirteen times fewer parameters, and matches it on clinical-trial retrieval" (Abstract)
> "all three stay within 0.03 nDCG@10 of [Ettin] outside the biomedical domain" (Abstract)

## Rubric
A 2 · B 2 · C 2 · D 2 · E 2 — beats Qwen3-Reranker-0.6B at 1/5 size, CPU-feasible, CrossEncoder-loadable → `reranker_models` value.

## Relevance for RAG-NIMBF
New axis value candidate: compare against `huggingface:BAAI/bge-reranker-v2-m3` with one axis changed. Weekly fit-check candidate.

## Status log
- 2026-12-17 screened

- 2026-12-21 proposed → proposals/arxiv-2612.26959/config.yaml
- 2026-12-21 impl-check: NIMBF exists, Blueprint missing
