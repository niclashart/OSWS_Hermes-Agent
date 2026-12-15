---
id: arxiv-2612.09880
title: "When Evidence Metrics Disagree? Controlled Evaluation of Budgeted Multi-Hop Question Answering"
authors: [CEAP authors]
year: 2026
score: 7
rubric: {A: 2, B: 2, C: 2, D: 2, E: 1}
axis: [Evaluation]
status: fit
gap: context-compression-selection
screened: 2026-12-08
source: https://arxiv.org/abs/2612.09880
pdf: https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.09880/paper.pdf
summary: https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.09880/summary.md
tags: [rag-radar, Evaluation]
---
# CEAP: Controlled Evidence Allocation Evaluation Protocol

**Axis:** [[Evaluation]] · **Score:** 7/10 · [arXiv](https://arxiv.org/abs/2612.09880) · [PDF](https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.09880/paper.pdf)

## Core idea
Evaluation protocol for budgeted multi-hop RAG: source-bound evidence annotations, exact token-count check of what the reader sees, and matched-alternative comparisons against a shared anchor. Shows coverage/answer disagreements often stem from the match rule or unfair comparisons.

## Results
> "changing the definition of a match shifted measured coverage even when predictions were held fixed" (Abstract)

## Rubric
A 2 · B 2 · C 2 · D 2 · E 1 — evaluation-only; source-bound token-budgeted metrics exceed RAG-NIMBF's gold-doc metrics.

## Relevance for RAG-NIMBF
New evaluation component (evidence-budget metric) needed → likely `new-axis.md`.

## Status log
- 2026-12-08 screened
- 2026-12-15 gap → [[context-compression-selection]]
