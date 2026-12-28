---
id: arxiv-2612.37322
title: "Recursive Label-Driven Retrieval for Multi-Hop Question Answering"
authors: ["Sara Mazaheri", "et al."]
year: 2026
score: 8
rubric: {A: 2, B: 2, C: 2, D: 1, E: 1}
axis: [Retrieval]
status: fit
gap: query-decomposition
screened: 2026-12-24
source: https://arxiv.org/abs/2612.37322
pdf: https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.37322/paper.pdf
summary: https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.37322/summary.md
tags: [rag-radar, Retrieval]
---
# Recursive Label-Driven Retrieval for Multi-Hop Question Answering

**Axis:** [[Retrieval]] · **Score:** 8/10 · [arXiv](https://arxiv.org/abs/2612.37322) · [PDF](https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.37322/paper.pdf)

## Core idea
REGLAR extracts entities from the query, retrieves documents whose titles/labels match, re-extracts entities from them and repeats (fixed depth or until convergence). No graph or training; needs a label index and one LLM call per round.

## Results
> "The convergent variant reaches 72.60% EM and 78.50% F1 on 2WikiMultiHopQA" (Abstract)

> "increasing the fixed depth beyond d=1 produces relatively small and non-monotonic changes" (Sec. 4.2)

> "WebRAG is significantly better on HotpotQA" (Sec. 4.1)

## Rubric
A 2 · B 2 · C 2 · D 1 · E 1 — entity-title recursive retrieval for multi-hop, training-free

## Relevance for RAG-NIMBF
Retrieval axis; `retrieval_multihop` exists, but title/label-matched entity expansion does not.

## Status log
- 2026-12-24 screened
- 2026-12-28 fit → [[query-decomposition]]
