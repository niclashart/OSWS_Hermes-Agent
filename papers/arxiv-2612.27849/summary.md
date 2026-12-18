# Consensus-Anchored Expansion for Noise-Resilient Re-ranking (AgreRank) (arxiv-2612.27849)

**Score: 9/10** · [arXiv](https://arxiv.org/abs/2612.27849) · screened 2026-12-18 · SIGIR '26 (extended version) · CC BY 4.0

## Core idea
AgreRank is a training-free re-ranking method that exploits sparse-dense consensus: documents that both BM25 and the dense retriever rank highly act as verified anchors for pseudo-relevance query expansion, and a geometric gating step downweights candidates that drift from the original query vector. This improves the candidate pool before the cross-encoder stage without extra parameters or training.

## Results
> "On TREC Deep Learning 2021 and 2022, AgreRank improves over Dense+CE by 3.4-5.7% and over RRF+CE by 3.7-5.6% with the same retrieval and reranking models, achieving nDCG@10 of 0.706 and 0.627 with a lightweight 33M-parameter cross-encoder." (Abstract)
> "Of these, 141 (97%) fall in the consensus region where both retrievers rank the document highly." (Sec. 5.3, diagnostic corpus)
> "Compared with independent block scoring, inner listwise scoring reduces requests by 97.4%" — not this paper; see J2List. Ablation here: outer expansion largest gain source; gains require "no additional parameters or training" (Abstract).

## Rubric
A 2 · B 2 · C 2 · D 2 · E 1 — clear new retrieval/rerank-pipeline technique (A); two TREC DL datasets, strong baselines incl. RRF+CE, ablations (B); GitHub code CC BY / open (C); 33M cross-encoder, consumer GPU (D); E=1: needs sparse (BM25) + dense joint scoring in the internal adapter — hybrid fusion is a known RAG-NIMBF gap.

## Relevance for RAG-NIMBF
Not expressible today: requires hybrid BM25 + dense retrieval plus query-expansion in the internal adapter (`retrieval_strategy` supports only `similarity`/`mmr`). Gap: `hybrid-fusion` (candidate-level sparse-dense consensus, query expansion before reranking). See vault/Gaps.

## Status log
- 2026-12-18 screened
