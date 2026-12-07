---
id: arxiv-2612.01982
title: "Evaluating Sparse, Dense, and Hybrid Retrieval-Augmented Generation for Sinhala Question Answering"
authors: [Sinhala RAG study team]
year: 2026
score: 7
rubric: {A: 2, B: 2, C: 1, D: 2, E: 2}
axis: [Retrieval, Embedding, Evaluation]
status: proposed
screened: 2026-12-03
source: https://arxiv.org/abs/2612.01982
pdf: https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.01982/paper.pdf
summary: https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.01982/summary.md
tags: [rag-radar, Retrieval]
---
# Sparse, Dense, Hybrid RAG for Sinhala QA

**Axis:** [[Retrieval]] · **Score:** 7/10 · [arXiv](https://arxiv.org/abs/2612.01982) · [PDF](https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.01982/paper.pdf)

## Core idea
BM25 vs BGE-M3 vs hybrid retrieval across three Sinhala datasets, three generators, with bootstrap significance tests and oracle bounds.

## Results
> "BGE-M3 substantially outperformed BM25, while hybrid retrieval achieved the strongest overall retrieval performance." (Abstract)

> "Oracle retrieval significantly outperformed hybrid retrieval in 16 of 18 comparisons" (Abstract)

## Rubric
A 2 · B 2 · C 1 · D 2 · E 2 — dense/mmr expressible; true hybrid fusion missing in internal adapter.

## Relevance for RAG-NIMBF
`embedding_models: huggingface:BAAI/bge-m3`, `retrieval_strategy: [similarity, mmr]`; hybrid BM25+dense fusion = known gap.

## Status log
- 2026-12-03 screened
- 2026-12-07 fit-check: proposed
