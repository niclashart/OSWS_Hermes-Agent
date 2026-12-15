---
id: arxiv-2612.03623
title: "Web-to-Table: A Comparison of RAG Pipelines for Web-based Table Completion"
authors: [Web-to-Table team]
year: 2026
score: 7
rubric: {A: 2, B: 2, C: 2, D: 2, E: 1}
axis: [New-Techniques, Datasets]
status: fit
gap: evidence-sufficiency-gate
screened: 2026-12-03
source: https://arxiv.org/abs/2612.03623
pdf: https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.03623/paper.pdf
summary: https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.03623/summary.md
tags: [rag-radar, New-Techniques]
---
# Web-to-Table

**Axis:** [[New-Techniques]] · **Score:** 7/10 · [arXiv](https://arxiv.org/abs/2612.03623) · [PDF](https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.03623/paper.pdf)

## Core idea
Compares per-cell vs per-entity vs adaptive (evidence-insufficiency-triggered) retrieval for filling table cells from the live web; introduces W2T-Bench (1,200 cells).

## Results
> "It reached 89.9% cell accuracy against 85.1% and 70.4%, while issuing 41% fewer searches and incurring approximately 26% lower cost" (Abstract)

## Rubric
A 2 · B 2 · C 2 · D 2 · E 1 — adaptive re-retrieval beyond fixed-round multi-hop.

## Relevance for RAG-NIMBF
New axis: evidence-sufficiency-triggered re-search; W2T-Bench as a dataset adapter is non-trivial (live web).

## Status log
- 2026-12-03 screened
- 2026-12-07 fit-check: fit
- 2026-12-15 gap → [[evidence-sufficiency-gate]]
