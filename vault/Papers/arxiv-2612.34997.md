---
id: arxiv-2612.34997
title: "Looking Is Not Using: Training-Free LLM Reranking via OV-Circuit Attribution"
authors: [Yixuan Tang, Yi Yang]
year: 2026
score: 9
rubric: {A: 2, B: 2, C: 2, D: 2, E: 1}
axis: [Reranking]
status: fit
gap: llm-reranker-cascade
screened: 2026-12-25
source: https://arxiv.org/abs/2612.34997
pdf: https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.34997/paper.pdf
summary: https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.34997/summary.md
tags: [rag-radar, Reranking]
---
# Looking Is Not Using: Training-Free LLM Reranking via OV-Circuit Attribution

**Axis:** [[Reranking]] · **Score:** 9/10 · [arXiv](https://arxiv.org/abs/2612.34997) · [PDF](https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.34997/paper.pdf)

## Core idea
OVHead is a training-free reranker. A frozen LLM writes a brief answer, an answer direction is derived from hidden states with vs. without the passages, and each passage is scored by the positive OV-circuit projections of selected attention heads.

## Results
> "OVHead achieves the highest average NDCG@10 on all three backbones, reaching 49.33 on SmolLM3-3B, 53.44 on Qwen3-4B-Instruct, and 53.30 on Llama-3.1-8B-Instruct." (Sec. 4.2)

> "OVHead relies on white-box access to hidden states and at least partially relevant generated answers" (Sec. Conclusion)

## Rubric
A 2 · B 2 · C 2 · D 2 · E 1 — touches Reranking with a new LLM-based method; BEIR and BRIGHT-Pro, named training-free and supervised baselines; code at github.com/yixuantt/OVHead, MIT; 3B–8B open-weight models; needs a new white-box (transformers) reranker provider.

## Relevance for RAG-NIMBF
Not expressible: `reranker_model` only takes `huggingface:` cross-encoders (gap `llm-reranker-cascade`).

## Status log
- 2026-12-25 screened
- 2026-12-28 fit → [[llm-reranker-cascade]]
- 2026-12-28 impl-check: NIMBF missing, Blueprint missing
