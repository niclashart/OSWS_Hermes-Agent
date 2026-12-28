---
gap: late-interaction-retrieval
title: "Late-interaction / multi-vector retrieval and reranking (ColBERT, MaxSim)"
axis: Retrieval
status: open
papers: 6
effort: L
first_seen: 2026-11-01
updated: 2026-12-28
tags: [rag-radar, gap, Retrieval]
---
# Gap: Late-interaction / multi-vector retrieval and reranking (ColBERT, MaxSim)

**Axis:** [[Retrieval]] · **Papers:** 6 · **Effort:** L · **Status:** open

## What RAG-NIMBF would need
- Embedding provider kind `late-interaction` / `multi-vector` beside `dense` (e.g. via pylate or RAGatouille) with `encode_documents` / `encode_queries`
- `retrieval_strategy: maxsim` (Chamfer) over a multi-vector index: in-memory MaxSim searcher, LanceDB multi-vector support, or an MV-IVF-style index
- `late_interaction` reranker provider with `reranker_kernel` sub-axis (exact vs. int4 / approximate MaxSim kernels)
- Provider family that builds its own index and serves both retrieval and reranking, with a flag to disable the separate reranker
- Latency / QPS / index-memory reporting per configuration via the existing efficiency tracking
- Loader support for `trust_remote_code` and query/document prompts for late-interaction checkpoints (see [[hf-embedder-load-options]])

## Why not expressible today
`embedding_models` is a single-vector slot, `retrieval_strategy` only scores one vector per chunk, `vector_db_backend` (chroma, lancedb) is single-vector, and `reference/nimbf-capabilities.md` lists late interaction (ColBERT) reranking as a new provider.

## Evidence
| paper | screened | score | key result (verbatim quote, section) |
|---|---|---|---|
| [[hf-VAGOsolutions_SauerkrautLM-MoEdernColBERT-27M]] | 2026-11-01 | 8 | "German retrieval ahead of models up to 22× larger. MKQA de→en 0.690 vs. 0.671 for Qwen3-Embedding-0.6B." (model card) |
| [[arxiv-2611.09040]] | 2026-11-09 | 8 | "At $90\%$ Recall-$10$@$10$, MV-IVF achieves up to $8.03\times$ lower single-query latency and up to $173.5\times$ higher QPS than the baselines." (Abstract) |
| [[hf-dotproductx_breadbowl-embed-v1.3]] | 2026-11-27 | 8 | "Level with Qwen3-Embedding-0.6B + Qwen3-Reranker-0.6B on MS MARCO and DL19, and 5.5 nDCG@10 ahead on DL20." (model card) |
| [[2612.13986]] | 2026-12-10 | 9 | "the int4 rule loses up to 21% of its nDCG@10, and NumKong reaches about half of its exact score." (Abstract) |
| [[hf-Linkup-Platform_linkup-racine-late]] | 2026-12-22 | 8 | "a 150M encoder trained from scratch with BM25 text normalization, designed for efficient retrieval: 2× faster encoding" (model card, TL;DR) |
| [[hf-Linkup-Platform_linkup-racine-late-xs]] | 2026-12-22 | 8 | "a 17M encoder (3.9M non-emb) trained from scratch with BM25 text normalization, designed for efficient retrieval" (model card, TL;DR) |

## Effort & dependencies
Large (~1.5–2+ weeks): touches embedding providers, retrieval scoring, index lifecycle and efficiency metrics. A pylate-based Python path is the practical first adapter (MV-IVF C++ release status unclear; breadbowl CUDA path unvalidated). Visual multi-vector retrieval (ReLI) is tracked in [[multimodal-retrieval]].

## Status log
- 2026-12-15 migrated from proposals/*/new-axis.md (4 papers)
- 2026-12-28 +2: [[hf-Linkup-Platform_linkup-racine-late]], [[hf-Linkup-Platform_linkup-racine-late-xs]]
