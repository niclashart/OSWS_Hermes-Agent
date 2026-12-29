---
id: arxiv-2612.42790
title: "SAGE-I: Salience-Aware, Geometry-Free Compression of Multi-Vector Document Indexes"
authors: [Souhil Ouchene, Bilal Faye, Mustapha Lebbah, Hanane Azzag, Selma Khebbache]
year: 2026
score: 7
rubric: {A: 2, B: 2, C: 0, D: 2, E: 1}
axis: [Retrieval]
status: screened
screened: 2026-12-29
source: https://arxiv.org/abs/2612.42790
pdf: https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.42790/paper.pdf
summary: https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.42790/summary.md
tags: [rag-radar, Retrieval]
---
# SAGE-I

**Axis:** [[Retrieval]] · **Score:** 7/10 · [arXiv](https://arxiv.org/abs/2612.42790) · [PDF](https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.42790/paper.pdf)

## Core idea
Post-hoc compression of ColPali-style page indexes with a small salience head on a frozen backbone plus budgeted patch selection or fusion.

## Results
> "With 64 vectors per page, our geometry-free operator SAGE retains 96.6% of the uncompressed nDCG@5, compared with 95% for AGC, while requiring no backbone fine-tuning." (Abstract)

## Rubric
A 2 · B 2 · C 0 · D 2 · E 1 — two benchmarks with baseline, no code link, needs multi-vector provider.

## Relevance for RAG-NIMBF
No multi-vector retrieval and no visual-document pipeline.

## Status log
- 2026-12-29 screened
