---
id: arxiv-2612.01429
title: "Yuanbao-Reranker v1.5: Joint Pruning of FFN Width, Attention Heads, and Layer"
authors: [Tencent Yuanbao team]
year: 2026
score: 7
rubric: {A: 2, B: 2, C: 1, D: 2, E: 1}
axis: [Reranking]
status: rejected
screened: 2026-12-03
source: https://arxiv.org/abs/2612.01429
pdf: https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.01429/paper.pdf
summary: https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.01429/summary.md
tags: [rag-radar, Reranking]
---
# Yuanbao-Reranker v1.5

**Axis:** [[Reranking]] · **Score:** 7/10 · [arXiv](https://arxiv.org/abs/2612.01429) · [PDF](https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.01429/paper.pdf)

## Core idea
Structural pruning (FFN width, GQA heads, layer suffix) + ranking-aware recovery for decoder rerankers; released 0.410B / 2.370B dense checkpoints.

## Results
> "parameters decrease by 31.16–41.07% and analytical decoder FLOPs at 2,048 tokens by 39.35–49.25%, with Avg. decreases no greater than 2.06 points" (Abstract)

> "The 2.370B target achieves a 1.49× median end-to-end speedup on 100-candidate FiQA2018 queries" (Abstract)

## Rubric
A 2 · B 2 · C 1 (custom license) · D 2 · E 1 — decoder scoring, not `CrossEncoder`.

## Relevance for RAG-NIMBF
Needs a decoder-reranker provider; models screened separately (scored below 7 due to license).

## Status log
- 2026-12-03 screened
- 2026-12-07 fit-check: rejected — decoder-based rerankers need the same new reranker provider (not CrossEncoder); non-OSI license; gap already recorded
