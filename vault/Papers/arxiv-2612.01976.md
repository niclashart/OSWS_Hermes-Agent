---
id: arxiv-2612.01976
title: "D-ACR: Dialogue-Aware Context Retrieval for Long-Term Conversational Memory"
authors: [D-ACR team]
year: 2026
score: 7
rubric: {A: 2, B: 2, C: 1, D: 2, E: 1}
axis: [New-Techniques]
status: fit
gap: conversational-memory
screened: 2026-12-03
source: https://arxiv.org/abs/2612.01976
pdf: https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.01976/paper.pdf
summary: https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.01976/summary.md
tags: [rag-radar, New-Techniques]
---
# D-ACR

**Axis:** [[New-Techniques]] · **Score:** 7/10 · [arXiv](https://arxiv.org/abs/2612.01976) · [PDF](https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.01976/paper.pdf)

## Core idea
Query-time retrieval of relevant dialogue segments via KadaneDial (Kadane maximum-subarray adapted to dialogue) instead of offline-constructed memory units.

## Results
> "D-ACR achieves the highest retrieval hit and recall while retrieving fewer turns than other strong methods, and maintains stable performance regardless of the backbone LLM." (Abstract)

## Rubric
A 2 · B 2 · C 1 · D 2 · E 1 — conversational memory segmentation not a NIMBF axis.

## Relevance for RAG-NIMBF
Needs dialogue-history source + segmentation component + memory-benchmark dataset adapters.

## Status log
- 2026-12-03 screened
- 2026-12-07 fit-check: fit
- 2026-12-15 gap → [[conversational-memory]]
