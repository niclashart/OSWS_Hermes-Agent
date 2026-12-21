---
id: arxiv-2612.23681
title: "Are LLM Rankers Worth It? Compact Fine-Tuned Rankers on Two Financial Retrieval Tasks"
authors: [hutuhehe et al.]
year: 2026
score: 7
rubric: {A: 2, B: 2, C: 2, D: 2, E: 2}
axis: [Reranking]
status: fit
gap: llm-reranker-cascade
screened: 2026-12-16
source: https://arxiv.org/abs/2612.23681
pdf: https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.23681/paper.pdf
summary: https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.23681/summary.md
tags: [rag-radar, Reranking]
---
# Are LLM Rankers Worth It?

**Axis:** [[Reranking]] · **Score:** 7/10 · [arXiv](https://arxiv.org/abs/2612.23681) · [PDF](https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.23681/paper.pdf)

## Core idea
Fine-tuned compact MiniLM rerankers beat an LLM reranking pipeline (PRISM, 0.723 vs 0.712 nDCG@5 on FinAgentBench) at zero API cost; LLM reranking value depends on evidence accessibility and label quality. Much of PRISM's FiQA gain comes from a stronger retriever, not GPT-5 reranking.

## Results
> "our three-model MiniLM pipeline placed second among 50 teams (0.723 nDCG@5), above PRISM (0.712), with deterministic rankings and without its $0.146 per-query API cost" (Abstract)

## Rubric
A 2 · B 2 · C 2 · D 2 · E 2 — code open, CPU-scale rerankers, direct `reranker_models` slot.

## Relevance for RAG-NIMBF
Supports compact cross-encoders as strong `reranker_models` baseline values; cost/quality comparison expressible.

## Status log
- 2026-12-16 screened

- 2026-12-21 fit → [[llm-reranker-cascade]]
