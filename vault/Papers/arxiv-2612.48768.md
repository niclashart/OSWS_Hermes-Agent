---
id: arxiv-2612.48768
title: "Simeron Recall pairs dual-plane retrieval with encrypted and one-bit memory"
authors: [Konstantinos Sarantinos, Gregory Sarantinos]
year: 2026
score: 9
rubric: {A: 2, B: 2, C: 2, D: 2, E: 1}
axis: [Retrieval]
status: screened
screened: 2026-12-31
source: https://arxiv.org/abs/2612.48768
pdf: https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.48768/paper.pdf
summary: https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.48768/summary.md
tags: [rag-radar, Retrieval]
---
# Simeron Recall pairs dual-plane retrieval with encrypted and one-bit memory

**Axis:** [[Retrieval]] · **Score:** 9/10 · [arXiv](https://arxiv.org/abs/2612.48768) · [PDF](https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.48768/paper.pdf)

## Core idea
Training-free memory for frozen LLMs: retrieval routes over rotated spherical (RaBitQ) codes plus keyed lexical Bloom filters, the generator model reranks its own candidates, and payloads sit in an encrypted compressed vault (default) or a 1-bit weight bank. For RAG-NIMBF the interesting parts are the retrieval backend and generator self-reranking.

## Results
> "On every embedder, Simeron 4-bit RaBitQ surpasses pure BM25 on all six datasets and outperforms weighted SQLite strongly on pooled permutation tests, e.g., reaching 55.13 over 51.80 macro NDCG@10 on Qwen3-Embedding-0.6B" (Sec. Modern open embedders / BEIR)

> "a generic support prompt hurts counter-argument retrieval on ArguAna and pointwise QA dips slightly on Qwen2.5-7B." (Sec. Discussion)

## Rubric
A 2 · B 2 · C 2 · D 2 · E 1 — two-plus datasets with baselines, Apache-2.0 code, needs a new adapter.

## Relevance for RAG-NIMBF
Not a config value today: needs a new retrieval/vector-store backend and an LLM self-reranking provider.

## Status log
- 2026-12-31 screened
