---
id: hf-Linkup-Platform_linkup-racine-sparse
title: "Linkup-Platform/linkup-racine-sparse (150M SPLADE retriever, apache-2.0)"
authors: [Linkup-Platform]
year: 2026
score: 9
rubric: {A: 2, B: 2, C: 2, D: 2, E: 1}
axis: [Retrieval]
status: fit
gap: learned-sparse-retrieval
screened: 2026-12-23
source: https://huggingface.co/Linkup-Platform/linkup-racine-sparse
summary: https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/hf-Linkup-Platform_linkup-racine-sparse/summary.md
tags: [rag-radar, Retrieval]
---
# Linkup-Platform/linkup-racine-sparse (150M SPLADE retriever, apache-2.0)

**Axis:** [[Retrieval]] · **Score:** 9/10 · [HF model card](https://huggingface.co/Linkup-Platform/linkup-racine-sparse)

## Core idea
150M learned sparse (SPLADE) retriever with 50.4k-dim lexical vectors, trained from scratch on BM25-normalized text, up to 8,192 tokens, English.

## Results
> "Racine-sparse achieves strong performance across benchmarks, such as BEIR-13 at 59.3 (BEIR-15 at 57.0, 74.8 R@100), RELEVER at 36.8 and Finance at 75.1." (model card, TL;DR)

## Rubric
A 2 · B 2 · C 2 · D 2 · E 1 — A: learned sparse retrieval is not expressible today. B: BEIR with SPLADE-v3/SPARSEUP baselines (own numbers; BEIR-15 57.0 vs SPARSEUP-v2 57.2, evaluated at q128/d512). C: Apache-2.0 weights. D: 150M. E: needs a `SparseEncoder` provider and sparse index.

## Relevance for RAG-NIMBF
The collector slot line is not usable: this is a `SparseEncoder`, not a dense embedder. It needs a learned-sparse retrieval strategy (and `trust_remote_code`).

## Status log
- 2026-12-23 screened
- 2026-12-28 fit → [[learned-sparse-retrieval]]
- 2026-12-28 impl-check: NIMBF missing, Blueprint missing
