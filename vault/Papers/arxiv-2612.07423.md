---
id: arxiv-2612.07423
title: "EdgeVDB: A 324 KB Vector Database for Sub-Millisecond On-Device RAG"
authors: [EdgeVDB authors]
year: 2026
score: 7
rubric: {A: 2, B: 2, C: 2, D: 1, E: 0}
axis: [Vector-Store]
status: fit
gap: vector-index-backends
screened: 2026-12-08
source: https://arxiv.org/abs/2612.07423
pdf: https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.07423/paper.pdf
summary: https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.07423/summary.md
tags: [rag-radar, Vector-Store]
---
# EdgeVDB: A 324 KB Vector Database for Sub-Millisecond On-Device RAG

**Axis:** [[Vector-Store]] · **Score:** 7/10 · [arXiv](https://arxiv.org/abs/2612.07423) · [PDF](https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.07423/paper.pdf)

## Core idea
Open-source 324 KB embedded vector DB (C++17, C interface, mobile bindings) bundling HNSW + BM25 + entity graph + replication for on-device RAG. Quantifies an HNSW pitfall: distance-only neighbour-list trimming destroys diversity links, recall plateaus on clustered data; fix costs one byte per node.

## Results
> "0.994 recall@10 at a median of 0.48 ms per query on the flagship ... 1.7 to 2.3 times faster than hnswlib and zvec at the same recall" (Abstract)

## Rubric
A 2 · B 2 · C 2 · D 1 · E 0 — fast edge vector store, but new backend adapter needed in RAG-NIMBF.

## Relevance for RAG-NIMBF
`vector_db_backend` = new adapter beyond `chroma`/`lancedb`; mainly relevant as edge/efficiency axis value.

## Status log
- 2026-12-08 screened
- 2026-12-15 gap → [[vector-index-backends]]
