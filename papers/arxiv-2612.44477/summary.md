---
id: arxiv-2612.44477
title: "Retrieval Layers: Fast End-to-End Retrieval with Sparse Attention"
score: 7
date: 2026-12-30
source: https://arxiv.org/abs/2612.44477
---

# Retrieval Layers: Fast End-to-End Retrieval with Sparse Attention — Score 7/10

## Core idea
Learnable sparse cross-attention layers inside the LLM look up pre-encoded corpus text during decoding instead of placing retrieved passages in the context. ReLay-LM is built on Qwen3-4B with a Qwen3-Embedding-0.6B document encoder.

## Key results (verbatim)
> "ReLay-LM significantly outperforms RAG@20 under a comparable SFT/RL setup (70.49% vs. 63.41%) while achieving 3.29x lower TTFT." (Sec. 4.2)

> "This reduction in TTFT comes at the minor cost of an 8.8% decrease in decoding throughput due to per-token retrieval." (Sec. 4.2)

## Rubric
A 2 · B 2 · C 1 · D 2 · E 0
- A: new RAG paradigm
- B: HotpotQA, MuSiQue, 2WikiMultihopQA vs RAG baselines
- C: code and weights linked, no license stated
- D: 4B model (cost benchmarks ran on two H100)
- E: replaces retriever and generator, framework redesign

## Affected axis
New-Techniques

Code: https://github.com/rohunagrawal/retrieval-layers
