# Efficient yet Effective: Visual Document Retrieval via Plug-and-Play Reconstructive Late Interaction

**Score: 8/10** · [arXiv](https://arxiv.org/abs/2612.10866) · screened 2026-12-09

## Core idea
For multi-vector visual document retrieval (ColPali-style), stores sparse SAE page-token codes instead of dense embeddings, retrieves candidates via a page-level sparse index, then reconstructs only candidate page tokens for MaxSim reranking against dense query tokens. Plug-and-play on frozen VDR backbones, with a recovery-oriented SAE training strategy.

## Key results (verbatim quotes)
> "Across four backbones on ViDoRe V1 and V2, ReLI remains within 1.24 nDCG@5 points of the uncompressed baseline while delivering 3.4x--38.9x storage compression and 5.0x--36.1x speedups." (Section 1 / Abstract)
> "In a larger-scale evaluation on the full English subset of MIRACL-VISION, it remains within 0.24 points of the uncompressed baseline and outperforms 1-bit PLAID by 0.63 points with 59.1% less storage" (Section 1)

## Rubric
A 2 · B 2 · C 1 · D 2 · E 1 — A2 efficiency technique for late-interaction retrieval/reranking (ColBERT family); B2 four backbones, ViDoRe V1/V2 + MIRACL-VISION, PLAID and SSR baselines; C1 code public (github.com/FFFFFFUN/ReLI), license not stated; D2 frozen backbones + small SAE decoder, feasible on consumer GPU; E1 late-interaction reranking is a new provider in RAG-NIMBF (only cross-encoders supported).

## Affected axis
Reranking

## Relevance for RAG-NIMBF
Reranking axis supports only sentence-transformers CrossEncoders; late interaction is listed as needing a new provider → New-Techniques (a `late_interaction` reranker provider with SAE-compressed index). Would also touch Document-Parsing (visual retrieval over page images).
