---
id: arxiv-2612.43014
title: "Small Vectors, Lost Meaning: Why Embedding Compression Reverses Fine-Grained Decisions that Benchmarks Miss"
authors: [Muhammad Imran, Tayyab Rasheed, Carlos Gómez-Rodríguez]
year: 2026
score: 7
rubric: {A: 2, B: 2, C: 0, D: 2, E: 1}
axis: [Vector-Store]
status: screened
screened: 2026-12-29
source: https://arxiv.org/abs/2612.43014
pdf: https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.43014/paper.pdf
summary: https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.43014/summary.md
tags: [rag-radar, Vector-Store]
---
# Small Vectors, Lost Meaning

**Axis:** [[Vector-Store]] · **Score:** 7/10 · [arXiv](https://arxiv.org/abs/2612.43014) · [PDF](https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.43014/paper.pdf)

## Core idea
Embedding truncation and quantization barely move benchmark scores but flip many fine-grained decisions. Flips are predictable from full-precision vectors; int8 rescoring removes most of the loss.

## Results
> "Binary codes keep 97% of benchmark performance yet reverse (flip) 30% of query–document negation decisions, against at most 7% on controls" (Abstract)

> "int8 rescoring of the binary candidates restores it." (Sec. 4.3)

## Rubric
A 2 · B 2 · C 0 · D 2 · E 1 — multi-dataset evidence, release announced without link, needs quantization backend and metric.

## Relevance for RAG-NIMBF
No config key for embedding quantization, truncation or rescoring; flip rate is not a metric.

## Status log
- 2026-12-29 screened
