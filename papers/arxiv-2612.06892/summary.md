# Reranking Misses the Bridge: Grounded-Bridge Reranking (GBR) — arxiv-2612.06892 (Score 8/10)

**Axis:** [[Reranking]] · **Score:** 8/10 · [arXiv](https://arxiv.org/abs/2612.06892) · [HTML](https://arxiv.org/html/2612.06892) · [Code](https://github.com/jeewooyoon-raondata/GBR-AAAI27)

## Core idea
On multi-hop QA the gold passage for a later hop is relevant to an intermediate *bridge entity*, not to the query surface, so relevance-based rerankers (cross-encoders, listwise LLMs) demote or drop it even when it is in the candidate pool. GBR is a training-free reranker: one LLM call recovers the bridge entity via a citation-backed reasoning chain; an LLM-free second stage grounds the bridge against the corpus via a named-entity index with a global-frequency gate. No graph, no training, retriever-orthogonal.

## Results
> "GBR ranks first on recall@5 in every evaluated retriever x benchmark cell (by up to 15 points over no reranking, with the gain significant on every multi-hop cell) and is never significantly worse than any baseline on F1, while decoding 3.5x fewer tokens than listwise reranking." (Abstract)

> "the cross-encoder frequently underperforms the no-rerank baseline, and listwise reranking helps only sporadically" (Sec. 1)

> "GBR wins recall@5 on all 48 Wikipedia multi-hop comparisons (4 retrievers x 3 benchmarks x 4 baselines; p<.001, paired bootstrap), and on all 16 MultiHop-RAG comparisons" (Sec. 1)

## Rubric
A 2 · B 2 · C 2 · D 1 · E 1 — A=2: new reranking technique (bridge-conditional selection, not query relevance); B=2: 4 retrievers x 6 benchmarks, 7,255 queries, paired bootstrap, ablation via oracle probe; C=2: code + data released (GitHub), training-free; D=1: needs one LLM call per query (works with small local models, but adds LLM dependency); E=1: LLM-based reranking = new provider, RAG-NIMBF reranker slot only supports cross-encoders.

## Relevance for RAG-NIMBF
Reranking axis only accepts `huggingface:<hf-id>` cross-encoders; GBR is an LLM+index pipeline → `new-axis.md` (LLM reranking provider). Evidence is strong: also shows the *default cross-encoder can hurt* multi-hop recall — a negative result worth a NIMBF experiment via `reranker_models: null` vs cross-encoder on multi-hop datasets.

## Status log
- 2026-12-08 screened
