---
id: arxiv-2611.22509
title: "MIPR: A Benchmark for Reasoning-Intensive Multimodal Intent-to-Product Retrieval with Multi-Category Solutions"
authors: [Qiang Li, et al.]
year: 2026
score: 9
rubric: {A: 2, B: 2, C: 2, D: 2, E: 1}
axis: [Datasets]
status: fit
gap: multimodal-retrieval
screened: 2026-11-19
source: https://arxiv.org/abs/2611.22509
pdf: https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2611.22509/paper.pdf
summary: https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2611.22509/summary.md
tags: [rag-radar, Datasets]
---
# MIPR: A Benchmark for Reasoning-Intensive Multimodal Intent-to-Product Retrieval with Multi-Category Solutions

**Axis:** [Datasets] · **Score:** 9/10 · [arXiv](https://arxiv.org/abs/2611.22509) · [PDF](https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2611.22509/paper.pdf)

## Core idea
MIPR: A Benchmark for Reasoning-Intensive Multimodal Intent-to-Product Retrieval with Multi-Category Solutions — see papers/ summary.

## Results

> "Reranking improves these scores to 60.11% and 67.00%, respectively, yet substantial gaps to the candidate-pool oracle remain." (Abstract)
> "<verbatim quote with numbers>" (Sec. <x>)

## Rubric

A 2 - B 2 - C 2 - D 2 - E 1 — multimodal retrieval benchmark; strong baselines + oracle, open HF dataset (C=2); feasible (D=2); multimodal dataset adapter (E=1)
A 9 · B 9 · C 9 · D 9 · E 9 — <one-line justification>

## Relevance for RAG-NIMBF
Datasets axis: HF dataset (leequeue/MIPR) loadable via hf-generic for text-only slice; multimodal queries need new adapter.

## Status log
- 2026-11-19 screened
- 2026-11-23 weekly fit: fit
- 2026-12-15 gap → [[multimodal-retrieval]]
