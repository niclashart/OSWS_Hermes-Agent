---
id: arxiv-2612.03679
title: "LEAN: Lightweight Evidence Extraction for Advanced Context Compression through Goal-aligned Training"
authors: [dltmddbs100 et al.]
year: 2026
score: 7
rubric: {A: 2, B: 2, C: 2, D: 2, E: 1}
axis: [New-Techniques]
status: fit
gap: context-compression-selection
screened: 2026-12-03
source: https://arxiv.org/abs/2612.03679
pdf: https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.03679/paper.pdf
summary: https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.03679/summary.md
tags: [rag-radar, New-Techniques]
---
# LEAN: Lightweight Evidence Extraction for Advanced Context Compression

**Axis:** [[New-Techniques]] · **Score:** 7/10 · [arXiv](https://arxiv.org/abs/2612.03679) · [PDF](https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.03679/paper.pdf)

## Core idea
Context compression via goal-aligned RL: reward = answer quality + compression rate; supervised warm-up, document-level inference. GitHub: https://github.com/dltmddbs100/LEAN

## Results
> "LEAN achieves a CR of 78.25%, only 0.78 percentage points above the oracle ... reaching 59.48 and 57.68 [semantic precision / SemF1]" (Results)

## Rubric
A 2 · B 2 · C 2 · D 2 · E 1 — compression not a RAG-NIMBF axis; open code+model; lightweight.

## Relevance for RAG-NIMBF
Needs a new compression component/adapter (token-budget context selection).

## Status log
- 2026-12-03 screened
- 2026-12-07 fit-check: fit
- 2026-12-15 gap → [[context-compression-selection]]
