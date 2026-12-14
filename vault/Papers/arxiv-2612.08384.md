---
id: arxiv-2612.08384
title: "Nostrano: Native Italian Retrieval Data and a Compact Reranker Trained on It"
authors: [Nostrano authors]
year: 2026
score: 7
rubric: {A: 1, B: 2, C: 2, D: 2, E: 2}
axis: [Reranking]
status: proposed
screened: 2026-12-08
source: https://arxiv.org/abs/2612.08384
pdf: https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.08384/paper.pdf
summary: https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.08384/summary.md
tags: [rag-radar, Reranking]
---
# Nostrano / Setaccio

**Axis:** [[Reranking]] · **Score:** 7/10 · [arXiv](https://arxiv.org/abs/2612.08384) · [PDF](https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.08384/paper.pdf)

## Core idea
Openly licensed Italian retrieval dataset (native Wikipedia + legislation, teacher-scored hard negatives) built on one consumer GPU in ~135 GPU-hours; Setaccio, a 135M Italian cross-encoder, distilled on it.

## Results
> "on par with the best model up to roughly 300M parameters and 2.3x faster than bge-reranker-v2-m3 on CPU" (Abstract)

## Rubric
A 1 · B 2 · C 2 · D 2 · E 2 — domain/language-specific (Italian), but Setaccio is a drop-in sentence-transformers cross-encoder.

## Relevance for RAG-NIMBF
`reranker_models: huggingface:<setaccio-id>` vs baseline `huggingface:BAAI/bge-reranker-v2-m3` — expressible, one axis.

## Status log
- 2026-12-08 screened
- 2026-12-14 fit-check: expressible (reranker axis) -> proposals/arxiv-2612.08384/config.yaml
