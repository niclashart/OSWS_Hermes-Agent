---
id: hf-Linkup-Platform_linkup-racine-late-xs
title: "Linkup-Platform/linkup-racine-late-xs (17M late-interaction embedder, apache-2.0)"
authors: [Linkup-Platform]
year: 2026
score: 8
rubric: {A: 1, B: 2, C: 2, D: 2, E: 1}
axis: [Embedding]
status: fit
gap: late-interaction-retrieval
screened: 2026-12-22
source: https://huggingface.co/Linkup-Platform/linkup-racine-late-xs
summary: https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/hf-Linkup-Platform_linkup-racine-late-xs/summary.md
tags: [rag-radar, Embedding]
---
# Linkup-Platform/linkup-racine-late-xs (17M late-interaction embedder, apache-2.0)

**Axis:** [[Embedding]] · **Score:** 8/10 · [HF model card](https://huggingface.co/Linkup-Platform/linkup-racine-late-xs)

## Core idea
17M-parameter (3.9M non-embedding) multi-vector retriever; tiny model with competitive BEIR-15 nDCG@10 vs 17M-33M late-interaction peers.

## Results
> "a 17M encoder (3.9M non-emb) trained from scratch with BM25 text normalization, designed for efficient retrieval" (model card, TL;DR). Card reports BEIR-15 54.9 and MTEB(eng,v2) Ret. 55.9 (xs, last column).

## Rubric
A1 much smaller at good quality but late-interaction niche; B2 BEIR/MTEB with peers; C2 Apache-2.0 + ST; D2 17M; E1 multi-vector needs late-interaction provider.

## Relevance for RAG-NIMBF
Slot: `embedding_models: huggingface:Linkup-Platform/linkup-racine-late-xs`.

## Status log
- 2026-12-22 screened
- 2026-12-28 fit → [[late-interaction-retrieval]]
- 2026-12-28 correction: the `embedding_models:` slot line does not apply, this is a multi-vector model
- 2026-12-28 impl-check: NIMBF missing, Blueprint missing
