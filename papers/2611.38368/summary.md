# 2611.38368 — Margin-Gated Cascade Reranking (MGCR)

**Link:** https://arxiv.org/abs/2611.38368 · 2026-11-27 · PDF in `papers/2611.38368/paper.pdf`

## Core idea
Training-free cascade: a cheap cross-encoder scores 50 candidates; a strong cross-encoder re-sorts a per-query prefix chosen by the first large gap (margin δ=0.1) in the cheap scores. The paper's main result is **negative**: the per-query gate adds nothing over fixed depth.

## Key results (verbatim)
> "At its default setting MGCR uses 14-17x fewer strong-reranker calls than reranking all 50 candidates, with 4.5-5.0x lower modelled reranking latency." (Abstract)
> "In all six settings the default is equivalent to always reranking the top three (paired equivalence within +/-0.01 nDCG@10)" (Abstract)
> "at matched call budgets MGCR is never detectably better than fixed top-k." (Abstract)
> "We conclude that cheap-score margins are too weak a signal for choosing reranking depth in this setup" (Abstract)

Setup: cheap reranker ms-marco-MiniLM-L-6-v2, strong reranker bge-reranker-v2-m3, SciFact/NFCorpus/FiQA with BM25 and dense (bge-small-en-v1.5) first stages.

## Rubric (7/10)
- A 1 — negative result on per-query rerank depth; marginal novelty (fixed top-k already expressible).
- B 2 — 3 datasets × 2 first stages, equivalence tests, randomisation controls, oracle analysis.
- C 1 — methods use open models; no explicit code release stated.
- D 2 — MiniLM + bge-reranker-v2-m3 on an RTX 5060 Ti.
- E 2 — cascade reranking maps to `reranker_models` + `reranker_top_k` (cheap prefix vs strong full rerank is configurable as fixed top-k comparison).

## Affected axis
Reranking (cascade depth = reranker_top_k budgeting; per-query gate NOT expressible).

## Source data (retrieved 2026-12-01)
Abstract + arxiv.org/html/2611.38368.
