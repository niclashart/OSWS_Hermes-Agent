# BandRank: Interval-Anchored ListMLE for Threshold-Transferable Pointwise Reranking (arxiv-2612.36574)

**Source:** https://arxiv.org/abs/2612.36574 · **Score:** 7/10 · **Axis:** Reranking

## Core idea
Training loss combining ListMLE with query-shared score bands so that one global relevance threshold transfers across queries. Released checkpoint is a video reranker.

## Key results (verbatim)
> "BandRank improves on the previous state of the art by 7.6 points in nDCG@5 and 5.1 points in Recall@5" (Abstract, MultiVENT 2.0)

> "On TREC DL (Table 5b), BandRank averages 72.6 nDCG@10, beating ERank-32B by 4.5 and Qwen3-Reranker-8B by 1.9 points" (cross-modal results)

## Rubric
- A 1: training objective; marginal for text RAG
- B 2: MultiVENT 2.0, MMDocIR, TREC DL vs RankVideo-8B, BCE, Qwen3 rerankers
- C 2: code github.com/qyx1121/BandRank and weights yixin1121/BandRank-8B, Apache-2.0
- D 2: 8B backbone
- E 0: text reranking needs own training; released weights are video-only

## Relevance for RAG-NIMBF
Reranking axis; no usable text checkpoint, so no experiment today.
