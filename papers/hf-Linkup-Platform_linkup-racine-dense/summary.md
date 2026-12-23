---
id: hf-Linkup-Platform_linkup-racine-dense
title: "Linkup-Platform/linkup-racine-dense (149M dense embedder, apache-2.0)"
score: 8
date: 2026-12-23
source: https://huggingface.co/Linkup-Platform/linkup-racine-dense
---

# Linkup-Platform/linkup-racine-dense (149M dense embedder, apache-2.0) — Score 8/10

## Core idea
149M dense bi-encoder (768-dim, 8,192 tokens, English) trained from scratch on BM25-normalized text; about 2x fewer tokens than standard BPE encoders.

## Reported numbers (verbatim, model card)
> "Racine-dense achieves strong performance across benchmarks, such as BEIR-15 at 56.2 (BEIR-13 at 58.4, +0.5 over DenseOn), MTEB(eng, v2) retrieval at 57.2, RELEVER at 35.3 and Finance at 71.1." (model card, TL;DR)

Size 150M class, license Apache 2.0. No `mteb` link provided.

## Rubric
A 1 · B 2 · C 2 · D 2 · E 1. A: ties DenseOn on BEIR-15, above gte-modernbert-base (55.2), no bge-m3/nomic comparison. B: BEIR-15 and domain sets with peer baselines (own numbers). C: Apache-2.0 weights. D: 149M. E: needs `trust_remote_code=True`, `PyStemmer`, `bm25s`; `benchmark/embedding.py` does not pass it.

## Affected axis
Embedding

## Slot line (from collector)
`embedding_models: huggingface:Linkup-Platform/linkup-racine-dense`

Slot `embedding_models: huggingface:Linkup-Platform/linkup-racine-dense` does **not** load as is: RAG-NIMBF calls `HuggingFaceEmbeddings(model_name=...)` without `trust_remote_code`. The `[Q]`/`[D]` prompts also require `encode_query()`/`encode_document()`.
