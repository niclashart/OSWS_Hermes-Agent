---
id: arxiv-2612.39862
title: "DevMem: An Efficient On-Device Personal Memory System for Smartphones"
authors: [Jiahe Dou, Bufang Yang, Liran Dong, Guoliang Xing, Zhenyu Yan]
year: 2026
score: 7
rubric: {A: 2, B: 2, C: 0, D: 2, E: 1}
axis: [New-Techniques]
status: fit
gap: conversational-memory
screened: 2026-12-28
source: https://arxiv.org/abs/2612.39862
pdf: https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.39862/paper.pdf
summary: https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.39862/summary.md
tags: [rag-radar, New-Techniques]
---
# DevMem: An Efficient On-Device Personal Memory System for Smartphones

**Axis:** [[New-Techniques]] · **Score:** 7/10 · [arXiv](https://arxiv.org/abs/2612.39862) · [PDF](https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.39862/paper.pdf)

## Core idea
DevMem keeps a lexical index over all screen records but pre-encodes only representative "anchor" passages per interaction trace, linked to related records. At query time it encodes further candidates on demand within a budget, fuses by retrieval origin (RRF variant) and selects complementary evidence.

## Results
> "DevMem performs best on both answering and retrieval, exceeding A-Mem, the strongest baseline, by 7.50 percentage points in answer accuracy and 6.80 points in Recall@10." (Sec. 5.3.1)

> "reducing the computational cost of memory construction by 89.6% and storage requirements by 71.0% compared with conventional full-encoding retrieval." (Abstract)

## Rubric
A 2 · B 2 · C 0 · D 2 · E 1 — two datasets with baselines; no code; needs a new indexing component.

## Relevance for RAG-NIMBF
Not expressible: selective embedding plus query-time encoding is no existing retrieval knob.

## Status log
- 2026-12-28 screened
- 2026-12-28 fit → [[conversational-memory]]
