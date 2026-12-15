---
gap: vector-index-backends
title: "Pluggable ANN index / quantization and additional vector-store backends"
axis: Vector-Store
status: open
papers: 2
effort: M
first_seen: 2026-11-04
updated: 2026-12-15
tags: [rag-radar, gap, Vector-Store]
---
# Gap: Pluggable ANN index / quantization and additional vector-store backends

**Axis:** [[Vector-Store]] · **Papers:** 2 · **Effort:** M · **Status:** open

## What RAG-NIMBF would need
- Config keys `vector_index: backend-default | hnsw | ivf | …` and `vector_quantization: none | pq | rabitq | binary`, via an in-memory ANN adapter (Vectorium / kANNolo) or new backends
- Additional `vector_db_backend` values (e.g. on-device `edgevdb`)
- Efficiency reporting: recall@k vs. latency / QPS, index memory footprint

## Why not expressible today
`vector_db_backend` accepts only `chroma` and `lancedb`, which hide ANN index internals, so index type, quantization and footprint are not benchmark axes.

## Evidence
| paper | screened | score | key result (verbatim quote, section) |
|---|---|---|---|
| [[arxiv-2611.03927]] | 2026-11-04 | 8 | "our Product Quantization matches Faiss in accuracy at competitive speed, our RaBitQ and HNSW match or outperform their reference implementations, and our IVF outperforms Faiss." (Abstract) |
| [[arxiv-2612.07423]] | 2026-12-08 | 7 | "0.994 recall@10 at a median of 0.48 ms per query on the flagship ... 1.7 to 2.3 times faster than hnswlib and zvec at the same recall" (Abstract) |

## Effort & dependencies
Medium (~1–2 weeks): one in-memory ANN adapter with pluggable index / quantizer plus efficiency wiring; libraries are open source with Python bindings.

## Status log
- 2026-12-15 migrated from proposals/*/new-axis.md (2 papers)
