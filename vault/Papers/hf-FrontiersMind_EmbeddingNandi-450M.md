---
id: hf-FrontiersMind_EmbeddingNandi-450M
title: "EmbeddingNandi-450M — open long-context multilingual embedder"
authors: [FrontiersMind]
year: 2026
score: 8
rubric: {A: 2, B: 2, C: 2, D: 2, E: 2}
axis: [Embedding]
status: proposed
screened: 2026-11-29
source: https://huggingface.co/FrontiersMind/EmbeddingNandi-450M
pdf: 
summary: https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/hf-FrontiersMind_EmbeddingNandi-450M/summary.md
tags: [rag-radar, Embedding]
---
# EmbeddingNandi-450M

**Axis:** [[Embedding]] · **Score:** 8/10 · [Model card](https://huggingface.co/FrontiersMind/EmbeddingNandi-450M) · no PDF (HF model)

## Core idea
Open Apache-2.0 embedder (445M params) for English, 13 Indic languages, Arabic, Indonesian/Malay with 32K-token context, 1024-dim Matryoshka vectors (cuttable to 128–768), SentenceTransformer-loadable with `trust_remote_code=True`.

## Results
> "Mean task scores on MTEB(eng, v2) (41 tasks), MTEB(Code, v1) (12 tasks) and MTEB(Indic, v1) (20 tasks)" — average 74.22 vs Qwen3-Embedding-0.6B 69.69; Indic retrieval 90.89 vs Qwen3 78.25. English MTEB (67.61) below Qwen3 (70.09).

## Rubric
A 2 · B 2 · C 2 · D 2 · E 2 — long-context multilingual (Indic/Arabic) embedder beating Qwen3 on Indic/Code MTEB; Apache-2.0; 445M on consumer GPU; SentenceTransformer-loadable → direct `embedding_models: huggingface:` slot.

## Relevance for RAG-NIMBF
`embedding_models: huggingface:FrontiersMind/EmbeddingNandi-450M` (one-axis experiment vs current default). Long-context benefit needs large chunks; requires `trust_remote_code=True`.

## Status log
- 2026-11-29 screened
- 2026-11-30 weekly fit: proposed (config.yaml, Embedding axis)
- 2026-11-30 impl-check: NIMBF partial, Blueprint missing
