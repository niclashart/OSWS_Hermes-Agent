---
id: arxiv-2612.40121
title: "GraphRAG Without a Graph Database: Dual-Index Triplet Retrieval on a Standard Search Engine"
authors: [Yeongji Noh, Mintae Kim, Youngsub Han, Byoung-Ki Jeon, Sangyeob Lee]
year: 2026
score: 7
rubric: {A: 2, B: 2, C: 0, D: 2, E: 1}
axis: [Retrieval]
status: fit
gap: graph-retrieval
screened: 2026-12-26
source: https://arxiv.org/abs/2612.40121
pdf: https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.40121/paper.pdf
summary: https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.40121/summary.md
tags: [rag-radar, Retrieval]
---
# GraphRAG Without a Graph Database: Dual-Index Triplet Retrieval on a Standard Search Engine

**Axis:** [[Retrieval]] · **Score:** 7/10 · [arXiv](https://arxiv.org/abs/2612.40121) · [PDF](https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.40121/paper.pdf)

## Core idea
LLM-extracted (S,R,O) triplets are stored as a second index in the same text-search engine and retrieved by the same BM25 + dense + reranker pipeline, without a graph database or traversal.

## Results
> "inlining the identical verbalized triplets into document bodies lowers retrieval below the text-only baseline, while indexing them separately raises recall@10 by +9.1pp on a 762-query gold set." (Abstract)

> "Under the token-matched control the second index gains on four of five corpora and loses on ESCI (-0.69pp)" (Abstract)

> "on HotpotQA there is no end-to-end gain, as retrieval is already near-saturated." (Abstract)

## Rubric
A 2 · B 2 · C 0 · D 2 · E 1 — B=2: several corpora (MultiHop-RAG, HotpotQA, ESCI, industrial) vs text-only and HippoRAG2; C=0: no code link; E=1: triplet second index

## Relevance for RAG-NIMBF
Not expressible: RAG-NIMBF has no LLM triplet ingestion or second index (gaps `graph-retrieval`, `ingestion-llm-enrichment`).

## Status log
- 2026-12-26 screened
- 2026-12-28 fit → [[graph-retrieval]]
