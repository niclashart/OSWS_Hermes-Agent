---
id: arxiv-2612.50226
title: "When Memory Misleads: Learning Task-Conditioned Applicability for Reliable Conversational Memory"
authors: [Beichen Huang, Zongxi Li, Haoran Xie]
year: 2026
score: 8
rubric: {A: 2, B: 2, C: 1, D: 2, E: 1}
axis: [New-Techniques]
status: screened
screened: 2027-01-01
source: https://arxiv.org/abs/2612.50226
pdf: https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.50226/paper.pdf
summary: https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.50226/summary.md
tags: [rag-radar, New-Techniques]
---
# When Memory Misleads: Learning Task-Conditioned Applicability for Reliable Conversational Memory

**Axis:** [[New-Techniques]] · **Score:** 8/10 · [arXiv](https://arxiv.org/abs/2612.50226) · [PDF](https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.50226/paper.pdf)

## Core idea
A branch on a frozen reranker decides whether a retrieved memory applies to the current task.

## Results
> "TCAL cuts Qwen3.5-27B BenchPreS misuse from 76.5% to 2.8% while lifting appropriate application to 83.6%." (Abstract)

## Rubric
A 2 · B 2 · C 1 · D 2 · E 1 — new memory filter; needs a new component.

## Relevance for RAG-NIMBF
No conversational memory support (`conversational-memory` gap).

## Status log
- 2027-01-01 screened
