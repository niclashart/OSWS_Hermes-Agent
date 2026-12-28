---
gap: hf-embedder-load-options
title: "Loader options for HuggingFace embedders (trust_remote_code, query/document prompts)"
axis: Embedding
status: open
papers: 1
effort: S
first_seen: 2026-12-28
updated: 2026-12-28
tags: [rag-radar, gap, Embedding]
---
# Gap: Loader options for HuggingFace embedders (trust_remote_code, query/document prompts)

**Axis:** [[Embedding]] · **Papers:** 1 · **Effort:** S · **Status:** open

## What RAG-NIMBF would need
- `embedding_trust_remote_code: <bool>` passed as `model_kwargs` to `HuggingFaceEmbeddings`
- Separate query / document encoding (`encode_query` / `encode_document` or configured prompts)
- Extra dependencies `PyStemmer`, `bm25s` for Racine models

## Why not expressible today
`embedding_model` only takes an ID; `benchmark/embedding.py:262` calls `HuggingFaceEmbeddings(model_name=model_name)` with no load options.

## Evidence
| paper | screened | score | key result (verbatim quote, section) |
|---|---|---|---|
| [[hf-Linkup-Platform_linkup-racine-dense]] | 2026-12-23 | 8 | "Racine-dense achieves strong performance across benchmarks, such as BEIR-15 at 56.2 (BEIR-13 at 58.4, +0.5 over DenseOn), MTEB(eng, v2) retrieval at 57.2, RELEVER at 35.3 and Finance at 71.1." (model card, TL;DR) |

## Effort & dependencies
Small: two config keys in the embedding provider. Open: the existing EmbeddingNandi proposals also note that they require `trust_remote_code=True`, so they are presumably blocked by the same gap.

## Status log
- 2026-12-28 opened from [[hf-Linkup-Platform_linkup-racine-dense]]
