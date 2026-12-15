---
id: arxiv-2612.10866
title: "Efficient yet Effective: Visual Document Retrieval via Plug-and-Play Reconstructive Late Interaction"
authors: [see arXiv]
year: 2026
score: 8
rubric: {A: 2, B: 2, C: 1, D: 2, E: 1}
axis: [Reranking]
status: fit
gap: multimodal-retrieval
screened: 2026-12-09
source: https://arxiv.org/abs/2612.10866
pdf: https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.10866/paper.pdf
summary: https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.10866/summary.md
tags: [rag-radar, Reranking]
---
# Efficient yet Effective: Visual Document Retrieval via Plug-and-Play Reconstructive Late Interaction

**Axis:** [[Reranking]] · **Score:** 8/10 · [arXiv](https://arxiv.org/abs/2612.10866) · [PDF](https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.10866/paper.pdf)

## Core idea
For multi-vector visual document retrieval (ColPali-style), stores sparse SAE page-token codes instead of dense embeddings, retrieves candidates via a page-level sparse index, then reconstructs only candidate page tokens for MaxSim reranking against dense query tokens. Plug-and-play on frozen VDR backbones, with a recovery-oriented SAE training strategy.

## Results
> "Across four backbones on ViDoRe V1 and V2, ReLI remains within 1.24 nDCG@5 points of the uncompressed baseline while delivering 3.4x--38.9x storage compression and 5.0x--36.1x speedups." (Section 1 / Abstract)

## Rubric
A 2 · B 2 · C 1 · D 2 · E 1 — A2 efficiency technique for late-interaction retrieval/reranking (ColBERT family); B2 four backbones, ViDoRe V1/V2 + MIRACL-VISION, PLAID and SSR baselines; C1 code public (github.com/FFFFFFUN/ReLI), license not stated; D2 frozen backbones + small SAE decoder, feasible on consumer GPU; E1 late-interaction reranking is a new provider in RAG-NIMBF (only cross-encoders supported).

## Relevance for RAG-NIMBF
Reranking axis supports only sentence-transformers CrossEncoders; late interaction is listed as needing a new provider → New-Techniques (a `late_interaction` reranker provider with SAE-compressed index). Would also touch Document-Parsing (visual retrieval over page images).

## Status log
- 2026-12-09 screened
- 2026-12-15 gap → [[multimodal-retrieval]]
