---
id: hf-Linkup-Platform_linkup-racine-late
title: "Linkup-Platform/linkup-racine-late (149M late-interaction embedder, apache-2.0)"
authors: [Linkup-Platform]
year: 2026
score: 8
rubric: {A: 1, B: 2, C: 2, D: 2, E: 1}
axis: [Embedding]
status: fit
gap: late-interaction-retrieval
screened: 2026-12-22
source: https://huggingface.co/Linkup-Platform/linkup-racine-late
summary: https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/hf-Linkup-Platform_linkup-racine-late/summary.md
tags: [rag-radar, Embedding]
---
# Linkup-Platform/linkup-racine-late (149M late-interaction embedder, apache-2.0)

**Axis:** [[Embedding]] · **Score:** 8/10 · [HF model card](https://huggingface.co/Linkup-Platform/linkup-racine-late)

## Core idea
149M ColBERT-style multi-vector retriever (ModernBERT-style, BM25 text normalization), strong BEIR-15 nDCG@10 among ~150M late-interaction encoders.

## Results
> "a 150M encoder trained from scratch with BM25 text normalization, designed for efficient retrieval: 2× faster encoding" (model card, TL;DR). BEIR-15, MTEB(eng,v2) Ret., CURE, MIRACL, MLDR tables vs peers in card.

## Rubric
A1 niche late-interaction option; B2 BEIR/MTEB + many domain sets with peer baselines; C2 Apache-2.0 + ST MultiVectorEncoder; D2 149M; E1 multi-vector needs a late-interaction provider.

## Relevance for RAG-NIMBF
Slot: `embedding_models: huggingface:Linkup-Platform/linkup-racine-late`.

## Status log
- 2026-12-22 screened
- 2026-12-28 fit → [[late-interaction-retrieval]]
- 2026-12-28 correction: the `embedding_models:` slot line does not apply, this is a multi-vector model
