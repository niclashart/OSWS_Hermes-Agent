---
id: arxiv-2611.22766
title: "StitchRAG: Constructing Compact and Evidence-Preserving Contexts for RAG with Diffusion-Based Stitching"
authors: [Minsang Kim, et al.]
year: 2026
score: 7
rubric: {A: 2, B: 2, C: 1, D: 1, E: 1}
axis: [New-Techniques]
status: fit
gap: context-compression-selection
screened: 2026-11-19
source: https://arxiv.org/abs/2611.22766
pdf: https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2611.22766/paper.pdf
summary: https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2611.22766/summary.md
tags: [rag-radar, New-Techniques]
---
# StitchRAG: Constructing Compact and Evidence-Preserving Contexts for RAG with Diffusion-Based Stitching

**Axis:** [New-Techniques] · **Score:** 7/10 · [arXiv](https://arxiv.org/abs/2611.22766) · [PDF](https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2611.22766/paper.pdf)

## Core idea
StitchRAG: Constructing Compact and Evidence-Preserving Contexts for RAG with Diffusion-Based Stitching — see papers/ summary.

## Results

> "Experiments on five open-domain QA benchmarks show that StitchRAG consistently outperforms diverse multi-step and compression baselines." (Abstract)
> "<verbatim quote with numbers>" (Sec. <x>)

## Rubric

A 2 - B 2 - C 1 - D 1 - E 1 — context compression via diffusion stitching = new technique; strong multi-benchmark evidence; code unclear (C=1); diffusion model cost (D=1); needs new component (E=1)
A 7 · B 7 · C 7 · D 7 · E 7 — <one-line justification>

## Relevance for RAG-NIMBF
Not expressible today (context compression under token budget is listed as not expressible). Weekly fit check -> new-axis.md.

## Status log
- 2026-11-19 screened
- 2026-11-23 weekly fit: fit
- 2026-12-15 gap → [[context-compression-selection]]
