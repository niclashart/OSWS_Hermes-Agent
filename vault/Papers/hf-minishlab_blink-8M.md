---
id: hf-minishlab_blink-8M
title: "minishlab/blink-8M (8M static embedder, MIT)"
authors: [minishlab]
year: 2026
score: 9
rubric: {A: 1, B: 2, C: 2, D: 2, E: 2}
axis: [Embedding]
status: proposed
screened: 2026-12-22
source: https://huggingface.co/minishlab/blink-8M
summary: https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/hf-minishlab_blink-8M/summary.md
tags: [rag-radar, Embedding]
---
# minishlab/blink-8M (8M static embedder, MIT)

**Axis:** [[Embedding]] · **Score:** 9/10 · [HF model card](https://huggingface.co/minishlab/blink-8M)

## Core idea
Static (no-transformer) embedding model, 30,000×256 table, mean pooling; best of its size class on MTEB retrieval; CPU-fast baseline.

## Results
> "blink-8M | 55.35 (mean) | 38.86 (Retrieval) | 43.12 (Reranking)" vs "potion-base-8M | 53.30 | 31.22 | 41.79" (model card, MTEB(eng, v2), 256 dims). Card also reports RTEB mean nDCG@10 30.76 (best of compared static models).

## Rubric
A1 only better than other static models, not bge-m3-class; B2 MTEB+RTEB, many baselines; C2 MIT; D2 CPU; E2 loadable via SentenceTransformer.

## Relevance for RAG-NIMBF
Slot: `embedding_models: huggingface:minishlab/blink-8M`.

## Status log
- 2026-12-22 screened
- 2026-12-28 proposed: proposals/hf-minishlab_blink-8M/config.yaml
- 2026-12-28 impl-check: NIMBF exists, Blueprint missing
