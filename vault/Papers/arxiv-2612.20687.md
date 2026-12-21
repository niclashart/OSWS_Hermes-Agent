---
id: arxiv-2612.20687
title: "MSFC: Learning Utility-Aware Context Selection for Tool Calling in Large Language Models"
authors: [anonymous/et al. (see arXiv listing)]
year: 2026
score: 7
rubric: {A: 1, B: 2, C: 1, D: 2, E: 1}
axis: [New-Techniques]
status: fit
gap: context-compression-selection
screened: 2026-12-15
source: https://arxiv.org/abs/2612.20687
pdf: https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.20687/paper.pdf
summary: https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.20687/summary.md
tags: [rag-radar, New-Techniques]
---
# MSFC: Learning Utility-Aware Context Selection for Tool Calling in Large Language Models

**Axis:** [[New-Techniques]] · **Score:** 7/10 · [arXiv](https://arxiv.org/abs/2612.20687) · [PDF](https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.20687/paper.pdf)

## Core idea
Inference-time function-calling improvement for frozen LLMs: retrieve candidate demonstrations from a memory bank, rerank with a learned utility scorer targeting structured-call correctness, insert top-k into a structured prompt. Adds pooled ToolACE/Hammer/xLAM benchmark with Acc-L0/Acc-L1.

## Results
> "Across three Qwen3.5 model sizes, MSFC scores higher on both metrics than Zero-Memory, Static-Memory, Dense-Select, Sparse-Select (BM25), and the two cluster-based baselines." (Abstract)

## Rubric
A 1 · B 2 · C 1 · D 2 · E 1 — demonstration-memory selection for tool calling is RAG-adjacent, not a core RAG axis; solid pooled-benchmark evidence; license unstated; Qwen3.5-9B feasible; learned utility reranker = new component (no NIMBF slot for demonstration rerankers).

## Relevance for RAG-NIMBF
Marginal: retrieve-then-rerank pattern exists (Reranking axis), but NIMBF rerankers score answer evidence, not tool-call demonstrations. No config value today.

## Status log
- 2026-12-15 screened

- 2026-12-21 fit → [[context-compression-selection]]
