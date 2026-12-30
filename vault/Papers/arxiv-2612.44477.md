---
id: arxiv-2612.44477
title: "Retrieval Layers: Fast End-to-End Retrieval with Sparse Attention"
authors: [Rohun Agrawal, Hongfei Zhang]
year: 2026
score: 7
rubric: {A: 2, B: 2, C: 1, D: 2, E: 0}
axis: [New-Techniques]
status: screened
screened: 2026-12-30
source: https://arxiv.org/abs/2612.44477
pdf: https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.44477/paper.pdf
summary: https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.44477/summary.md
tags: [rag-radar, New-Techniques]
---
# Retrieval Layers: Fast End-to-End Retrieval with Sparse Attention

**Axis:** [[New-Techniques]] · **Score:** 7/10 · [arXiv](https://arxiv.org/abs/2612.44477) · [PDF](https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.44477/paper.pdf)

## Core idea
Learnable sparse cross-attention layers inside the LLM look up pre-encoded corpus text during decoding instead of placing retrieved passages in the context. ReLay-LM is built on Qwen3-4B with a Qwen3-Embedding-0.6B document encoder.

## Results
> "ReLay-LM significantly outperforms RAG@20 under a comparable SFT/RL setup (70.49% vs. 63.41%) while achieving 3.29x lower TTFT." (Sec. 4.2)

> "This reduction in TTFT comes at the minor cost of an 8.8% decrease in decoding throughput due to per-token retrieval." (Sec. 4.2)

## Rubric
A 2 · B 2 · C 1 · D 2 · E 0 — A: new RAG paradigm; B: HotpotQA, MuSiQue, 2WikiMultihopQA vs RAG baselines; C: code and weights linked, no license stated; D: 4B model (cost benchmarks ran on two H100); E: replaces retriever and generator, framework redesign

## Relevance for RAG-NIMBF
Not expressible: needs a custom model runtime; only reachable as an external `rag_system_adapter: http` service.

## Status log
- 2026-12-30 screened
