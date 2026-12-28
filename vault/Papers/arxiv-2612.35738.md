---
id: arxiv-2612.35738
title: "Are We Done with Multi-Hop RAG? An Evidence-Ladder Audit of Five QA Benchmarks"
authors: ["Anjishnu Kumar", "et al."]
year: 2026
score: 7
rubric: {A: 2, B: 2, C: 0, D: 2, E: 1}
axis: [Evaluation]
status: fit
gap: evaluation-run-protocols
screened: 2026-12-24
source: https://arxiv.org/abs/2612.35738
pdf: https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.35738/paper.pdf
summary: https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.35738/summary.md
tags: [rag-radar, Evaluation]
---
# Are We Done with Multi-Hop RAG? An Evidence-Ladder Audit of Five QA Benchmarks

**Axis:** [[Evaluation]] · **Score:** 7/10 · [arXiv](https://arxiv.org/abs/2612.35738) · [PDF](https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.35738/paper.pdf)

## Core idea
Holds the reader fixed and varies only evidence (none, dense, HippoRAG 2, strongest pipeline, gold) to test whether a benchmark still measures retrieval.

## Results
> "On three benchmarks, the strongest pipeline improves on dense retrieval by at most 3.5 F1 for two reader families" (Abstract)

> "Questions that explicitly name every entity they need as evidence show no detectable gain from stronger retrieval." (Abstract)

> "the embedder dominates: NV-Embed-v2 raised MuSiQue dense recall@5 by 17.1 points over e5-large-v2" (Sec. 4)

## Rubric
A 2 · B 2 · C 0 · D 2 · E 1 — evidence ladder: HotpotQA, NQ, PopQA are retrieval-saturated

## Relevance for RAG-NIMBF
Evaluation/Datasets axis: decides which multi-hop sets can separate retrieval variants.

## Status log
- 2026-12-24 screened
- 2026-12-28 fit → [[evaluation-run-protocols]]
