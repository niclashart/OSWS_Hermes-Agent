# EdgeVDB: A 324 KB Vector Database for Sub-Millisecond On-Device RAG — arxiv-2612.07423 (Score 7/10)

**Axis:** [[Vector-Store]] · **Score:** 7/10 · [arXiv](https://arxiv.org/abs/2612.07423) · [HTML](https://arxiv.org/html/2612.07423)

## Core idea
EdgeVDB is an open-source embedded vector database in C++17 (324 KB, single C interface with Kotlin/Swift/Python bindings) for on-device RAG on phones. Around an HNSW index it bundles BM25 and structural ranking, a rule-based entity graph, an object/relation store and device-to-device replication. Key technical contributions: (1) a quantified HNSW pitfall — trimming over-full neighbour lists by distance alone destroys diversity-selected long-range links, making recall plateau on clustered data; (2) an incremental link-maintenance scheme keeping neighbour-list diversity at one byte per node, without changing the file format.

## Results
> "Over 57,638 vectors it reaches 0.994 recall@10 at a median of 0.48 ms per query on the flagship and 0.61 to 0.72 ms on the mid-range devices, which is 1.7 to 2.3 times faster than hnswlib and zvec at the same recall, 6 to 12 times faster than an exhaustive scan, and roughly two orders of magnitude faster than sqlite-vec." (Abstract)

> "when over-full neighbour lists are trimmed by distance alone, the long-range links kept by diversity-based selection are lost, and on tightly clustered data recall plateaus regardless of search effort" (Abstract)

## Rubric
A 2 · B 2 · C 2 · D 1 · E 0 — A=2: new vector-store backend option (mobile/edge RAG as a new setting); B=2: four devices, real embeddings, baselines hnswlib/zvec/sqlite-vec/exhaustive; C=2: open source, C++17, Apache/MIT family license, released; D=1: target is phones, not consumer-GPU benchmark servers; E=0: adding a new `vector_db_backend` requires a new backend adapter in RAG-NIMBF, not a config value.

## Relevance for RAG-NIMBF
`vector_db_backend` currently supports only `chroma` and `lancedb`. EdgeVDB would be a third backend via a new adapter (VectorStore interface); interesting mainly as an efficiency/edge axis. Fit check likely → `new-axis.md` unless a lightweight adapter is justified.

## Status log
- 2026-12-08 screened
