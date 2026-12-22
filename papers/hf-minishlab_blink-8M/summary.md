---
id: hf-minishlab_blink-8M
title: "minishlab/blink-8M (8M static embedder, MIT)"
score: 9
date: 2026-12-22
source: https://huggingface.co/minishlab/blink-8M
---

# minishlab/blink-8M (8M static embedder, MIT) — Score 9/10

## Core idea
Static (no-transformer) embedding model, 30,000×256 table, mean pooling; best of its size class on MTEB retrieval; CPU-fast baseline.

## Reported numbers (verbatim, model card)
> "blink-8M | 55.35 (mean) | 38.86 (Retrieval) | 43.12 (Reranking)" vs "potion-base-8M | 53.30 | 31.22 | 41.79" (model card, MTEB(eng, v2), 256 dims). Card also reports RTEB mean nDCG@10 30.76 (best of compared static models).

## Rubric
A1 only better than other static models, not bge-m3-class; B2 MTEB+RTEB, many baselines; C2 MIT; D2 CPU; E2 loadable via SentenceTransformer.

## Ready-to-use slot
`embedding_models: huggingface:minishlab/blink-8M`

## Fit-check hook
Expressible as one-axis embedder swap vs current default embedder (see Existence/E note in rubric).
