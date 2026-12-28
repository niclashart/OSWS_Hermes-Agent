---
id: arxiv-2612.36574
title: "BandRank: Interval-Anchored ListMLE for Threshold-Transferable Pointwise Reranking"
authors: ["Yixin Qin", "et al."]
year: 2026
score: 7
rubric: {A: 1, B: 2, C: 2, D: 2, E: 0}
axis: [Reranking]
status: rejected
screened: 2026-12-24
source: https://arxiv.org/abs/2612.36574
pdf: https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.36574/paper.pdf
summary: https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.36574/summary.md
tags: [rag-radar, Reranking]
---
# BandRank: Interval-Anchored ListMLE for Threshold-Transferable Pointwise Reranking

**Axis:** [[Reranking]] · **Score:** 7/10 · [arXiv](https://arxiv.org/abs/2612.36574) · [PDF](https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.36574/paper.pdf)

## Core idea
Training loss combining ListMLE with query-shared score bands so that one global relevance threshold transfers across queries. Released checkpoint is a video reranker.

## Results
> "BandRank improves on the previous state of the art by 7.6 points in nDCG@5 and 5.1 points in Recall@5" (Abstract, MultiVENT 2.0)

> "On TREC DL (Table 5b), BandRank averages 72.6 nDCG@10, beating ERank-32B by 4.5 and Qwen3-Reranker-8B by 1.9 points" (cross-modal results)

## Rubric
A 1 · B 2 · C 2 · D 2 · E 0 — threshold-transferable reranker training (released weights video-only)

## Relevance for RAG-NIMBF
Reranking axis; no usable text checkpoint, so no experiment today.

## Status log
- 2026-12-24 screened
- 2026-12-28 rejected: released weights are video-only, no text reranking experiment possible
