---
id: arxiv-2612.00825
title: "How Does Soft Context Compression Adapt to New Knowledge? Test-Time Refinement on Top of Supervised Training"
authors: [Soft-compression study team]
year: 2026
score: 7
rubric: {A: 2, B: 2, C: 1, D: 2, E: 1}
axis: [New-Techniques]
status: fit
gap: context-compression-selection
screened: 2026-12-03
source: https://arxiv.org/abs/2612.00825
pdf: https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.00825/paper.pdf
summary: https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.00825/summary.md
tags: [rag-radar, New-Techniques]
---
# Soft Context Compression under New Knowledge

**Axis:** [[New-Techniques]] · **Score:** 7/10 · [arXiv](https://arxiv.org/abs/2612.00825) · [PDF](https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.00825/paper.pdf)

## Core idea
Soft compressors (PISCO/xRAG/ICAE) lose entities needed for new knowledge; test-time refinement (few gradient steps on stored passage vectors via reconstruction loss) recovers part of the gap without labels or generator updates.

## Results
> "the published PISCO trails its raw-passage reader by 22–28 percentage points" (Abstract)

> "applying refinement to the published PISCO, xRAG, and ICAE recovers 17–57% of the gap on every new-information test set." (Abstract)

## Rubric
A 2 · B 2 · C 1 · D 2 · E 1 — compression vectors + per-query refinement need new components.

## Relevance for RAG-NIMBF
Not expressible; new-axis material.

## Status log
- 2026-12-03 screened
- 2026-12-07 fit-check: fit
- 2026-12-15 gap → [[context-compression-selection]]
