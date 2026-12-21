---
id: arxiv-2612.20088
title: "Let the Request Read the Memory: Affordable Joint Computation for Implicit Memory Retrieval"
authors: [Zitong Shi, et al.]
year: 2026
score: 7
rubric: {A: 2, B: 2, C: 1, D: 2, E: 0}
axis: [New-Techniques]
status: fit
gap: conversational-memory
screened: 2026-12-15
source: https://arxiv.org/abs/2612.20088
pdf: https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.20088/paper.pdf
summary: https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.20088/summary.md
tags: [rag-radar, New-Techniques]
---
# Let the Request Read the Memory: Affordable Joint Computation for Implicit Memory Retrieval (ImpliRead)

**Axis:** [[New-Techniques]] · **Score:** 7/10 · [arXiv](https://arxiv.org/abs/2612.20088) · [PDF](https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.20088/paper.pdf)

## Core idea
Conversational-memory retrieval where relevance is implicit: memories stored once as frozen-LLM per-layer KV states, request-side LoRA adapters do a cheap list read (screening blocks of ≤32 memories) then a joint read scoring survivors — joint computation paid only for screened candidates. ImpliRead answers 70.66% of implicit cases at 0.36×/0.10× the latency/FLOPs of a fine-tuned Qwen3-Reranker-8B.

## Results
> "the reader answers 70.66% correctly with ImpliRead, against 44.34% with the strongest off-the-shelf model and 68.39% with Qwen3-Reranker-8B fine-tuned on ImpliMem, at 0.36x that reranker's latency and 0.10x its FLOPs" (Abstract)

## Rubric
A 2 · B 2 · C 1 · D 2 · E 0 — new implicit-memory retrieval technique; LoCoMo-Plus/InMind + ImpliMem with strong baselines/ablations; license unclear; Qwen3-8B+LoRA on consumer GPU; KV-state retriever needs a new component class.

## Relevance for RAG-NIMBF
Not expressible today: neither embedding-model nor CrossEncoder slots fit a KV-state joint reader with LoRA adapters. → candidate for `new-axis.md` (new retriever provider + trained request-side adapter).

## Status log
- 2026-12-15 screened

- 2026-12-21 fit → [[conversational-memory]]
