---
id: hf-Linkup-Platform_linkup-racine-dense
title: "Linkup-Platform/linkup-racine-dense (149M dense embedder, apache-2.0)"
authors: [Linkup-Platform]
year: 2026
score: 8
rubric: {A: 1, B: 2, C: 2, D: 2, E: 1}
axis: [Embedding]
status: fit
gap: hf-embedder-load-options
screened: 2026-12-23
source: https://huggingface.co/Linkup-Platform/linkup-racine-dense
summary: https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/hf-Linkup-Platform_linkup-racine-dense/summary.md
tags: [rag-radar, Embedding]
---
# Linkup-Platform/linkup-racine-dense (149M dense embedder, apache-2.0)

**Axis:** [[Embedding]] · **Score:** 8/10 · [HF model card](https://huggingface.co/Linkup-Platform/linkup-racine-dense)

## Core idea
149M dense bi-encoder (768-dim, 8,192 tokens, English) trained from scratch on BM25-normalized text; about 2x fewer tokens than standard BPE encoders.

## Results
> "Racine-dense achieves strong performance across benchmarks, such as BEIR-15 at 56.2 (BEIR-13 at 58.4, +0.5 over DenseOn), MTEB(eng, v2) retrieval at 57.2, RELEVER at 35.3 and Finance at 71.1." (model card, TL;DR)

## Rubric
A 1 · B 2 · C 2 · D 2 · E 1 — A: ties DenseOn on BEIR-15, above gte-modernbert-base (55.2), no bge-m3/nomic comparison. B: BEIR-15 and domain sets with peer baselines (own numbers). C: Apache-2.0 weights. D: 149M. E: needs `trust_remote_code=True`, `PyStemmer`, `bm25s`; `benchmark/embedding.py` does not pass it.

## Relevance for RAG-NIMBF
Slot `embedding_models: huggingface:Linkup-Platform/linkup-racine-dense` does **not** load as is: RAG-NIMBF calls `HuggingFaceEmbeddings(model_name=...)` without `trust_remote_code`. The `[Q]`/`[D]` prompts also require `encode_query()`/`encode_document()`.

## Status log
- 2026-12-23 screened
- 2026-12-28 fit → [[hf-embedder-load-options]]
