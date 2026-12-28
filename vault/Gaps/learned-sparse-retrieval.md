---
gap: learned-sparse-retrieval
title: "Learned sparse (SPLADE) retrieval"
axis: Retrieval
status: open
papers: 1
effort: M
first_seen: 2026-12-28
updated: 2026-12-28
tags: [rag-radar, gap, Retrieval]
---
# Gap: Learned sparse (SPLADE) retrieval

**Axis:** [[Retrieval]] · **Papers:** 1 · **Effort:** M · **Status:** open

## What RAG-NIMBF would need
- `sparse_model: huggingface:<id>` loaded via sentence-transformers `SparseEncoder`
- Sparse inverted index and `retrieval_strategy: sparse` (and sparse as hybrid partner instead of BM25)
- `trust_remote_code` option for custom tokenizers

## Why not expressible today
`retrieval_strategy` supports only `similarity`, `mmr` and `hybrid` (BM25 + dense); no learned sparse encoder or index exists (nimbf-capabilities.md).

## Evidence
| paper | screened | score | key result (verbatim quote, section) |
|---|---|---|---|
| [[hf-Linkup-Platform_linkup-racine-sparse]] | 2026-12-23 | 9 | "Racine-sparse achieves strong performance across benchmarks, such as BEIR-13 at 59.3 (BEIR-15 at 57.0, 74.8 R@100), RELEVER at 36.8 and Finance at 75.1." (model card, TL;DR) |

## Effort & dependencies
Medium: one new encoder provider plus an in-memory inverted index; fusion can reuse the existing RRF path.

## Status log
- 2026-12-28 opened from [[hf-Linkup-Platform_linkup-racine-sparse]]
