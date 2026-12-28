---
id: arxiv-2612.34434
title: "Detecting Contextual Hallucinations by Pooling and Probing Attention-Head Outputs"
authors: [Steffen Castle, Maximilian Dustin Nasert, Christopher Ebert, Leonhard Hennig, Sebastian Möller, Nils Feldhus]
year: 2026
score: 7
rubric: {A: 2, B: 2, C: 1, D: 2, E: 0}
axis: [Evaluation]
status: fit
gap: grounding-abstention-metrics
screened: 2026-12-25
source: https://arxiv.org/abs/2612.34434
pdf: https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.34434/paper.pdf
summary: https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.34434/summary.md
tags: [rag-radar, Evaluation]
---
# Detecting Contextual Hallucinations by Pooling and Probing Attention-Head Outputs

**Axis:** [[Evaluation]] · **Score:** 7/10 · [arXiv](https://arxiv.org/abs/2612.34434) · [PDF](https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.34434/paper.pdf)

## Core idea
HeadAxis pools each attention head's current-value contributions over the generated tokens and trains a linear probe to separate supported from hallucinated responses.

## Results
> "Across four RAG hallucination benchmarks and three model families, HeadAxis performs strongly against existing white-box detectors, including both headwise probing and response-pooling baselines." (Sec. Conclusion)

> "Detectors retain predictive performance when transferred to unseen datasets" (Sec. Conclusion)

## Rubric
A 2 · B 2 · C 1 · D 2 · E 0 — new hallucination-detection method for evaluation; four RAG hallucination benchmarks vs white-box detectors; github.com/DFKI-NLP/headaxis, no license; 7B–8B class models; needs generator internals.

## Relevance for RAG-NIMBF
Not expressible: no white-box grounding metric (gap `grounding-abstention-metrics`).

## Status log
- 2026-12-25 screened
- 2026-12-28 fit → [[grounding-abstention-metrics]]
