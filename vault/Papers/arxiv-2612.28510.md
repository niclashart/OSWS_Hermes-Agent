---
id: arxiv-2612.28510
title: "QMMR: Quantum-Inspired Redundancy Control for Retrieval-Augmented Generation"
authors: [Mónica Sánchez-Bellido, Juan Pablo Consuegra-Ayala, Rafael Muñoz, Elena Lloret]
year: 2026
score: 8
rubric: {A: 2, B: 2, C: 1, D: 2, E: 1}
axis: [Reranking]
status: fit
gap: context-compression-selection
screened: 2026-12-18
source: https://arxiv.org/abs/2612.28510
pdf: https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.28510/paper.pdf
summary: https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.28510/summary.md
tags: [rag-radar, Reranking]
---
# QMMR: Quantum-Inspired Redundancy Control for RAG

**Axis:** [[Reranking]] · **Score:** 8/10 · [arXiv](https://arxiv.org/abs/2612.28510) · [PDF](https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.28510/paper.pdf)

## Core idea
Redundancy-aware reranking (MMR vs quantum-inspired density-matrix selection) in retrieve-then-rerank pipelines for multi-document summarisation; trades a moderate BERTScore drop for large redundancy reduction.

## Results
> "all redundancy-aware strategies reduce semantic redundancy … by up to 35.9% in the extractive setting and up to 46.5% in the abstractive one, at the cost of a moderate drop in BERTScore." (Abstract)

## Rubric
A 2 · B 2 · C 1 · D 2 · E 1 — no released code found (C=1); redundancy-as-metric not expressible in RAG-NIMBF evaluation axes (E=1).

## Relevance for RAG-NIMBF
MMR already an axis value; missing: semantic-redundancy evaluation metric → gap context-compression-selection / Evaluation evidence.

## Status log
- 2026-12-18 screened

- 2026-12-21 fit → [[context-compression-selection]]
