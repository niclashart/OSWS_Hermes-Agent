---
id: hf-srpone_zoowork-instinct-reranker-4b
title: "ZooWork-Instinct-Reranker-4B (Instinct-Reranker: From Ranking to Decisions in Retrieval)"
authors: [Siqiao Xue, Zexian Zhang, Ning Hu]
year: 2026
score: 8
rubric: {A: 2, B: 2, C: 2, D: 1, E: 1}
axis: [Reranking]
status: fit
gap: llm-reranker-cascade
screened: 2026-12-18
source: https://huggingface.co/srpone/zoowork-instinct-reranker-4b
paper: https://arxiv.org/abs/2612.00868
summary: https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/hf-srpone_zoowork-instinct-reranker-4b/summary.md
tags: [rag-radar, Reranking]
---
# ZooWork-Instinct-Reranker-4B

**Axis:** [[Reranking]] · **Score:** 8/10 · [Model card](https://huggingface.co/srpone/zoowork-instinct-reranker-4b) · [arXiv](https://arxiv.org/abs/2612.00868) · [GitHub](https://github.com/SerendipityOneInc/instinct-reranker)

## Core idea
4B Qwen3.5-based reranker that doubles as a calibrated decision model: `P(yes)` ranks candidates and a single 0.5 threshold decides keep/abstain across tasks without per-task tuning.

## Results
> "**Best average at its size**: 66.98 on nine benchmark families, vs 63.49 for `Qwen3-Reranker-4B` (+3.49)." (Model card)
> "Set F1 67.2 vs 55.0 and abstention 75.3 vs 65.1 for `Qwen3-Reranker-4B`." (Model card)

## Rubric
A 2 · B 2 · C 2 · D 1 · E 1 — strong gains on 9 public benchmarks; Apache 2.0; 4.7B near 24 GB edge; causal-LM scorer, not a sentence-transformers CrossEncoder → new provider needed.

## Relevance for RAG-NIMBF
Not a plug-in `reranker_models` value (CrossEncoder-only axis); keep/abstain thresholding beyond `reranker_top_k` also missing → gap `llm-reranker-cascade` / `evidence-sufficiency-gate` evidence.

## Status log
- 2026-12-18 screened

- 2026-12-21 fit → [[llm-reranker-cascade]]
