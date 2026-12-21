---
id: arxiv-2612.17483
title: "SEISMOS: A Statistical Signal Detection Framework for Semantic Chunking"
authors: [Ishtiak Mahmud Saad, Mominul Islam]
year: 2026
score: 10
rubric: {A: 2, B: 2, C: 2, D: 2, E: 2}
axis: [Chunking]
status: fit
gap: statistical-chunk-boundaries
screened: 2026-12-14
source: https://arxiv.org/abs/2612.17483
pdf: https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.17483/paper.pdf
summary: https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.17483/summary.md
tags: [rag-radar, Chunking]
---
# SEISMOS: A Statistical Signal Detection Framework for Semantic Chunking

**Axis:** [[Chunking]] · **Score:** 10/10 · [arXiv](https://arxiv.org/abs/2612.17483) · [PDF](https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.17483/paper.pdf) · [Code (MIT)](https://github.com/SEISMOS-sc/SEISMOS-sc)

## Core idea
Models consecutive sentence-embedding cosine similarities as a document-level signal and places chunk boundaries where a variance-normalized discrete Laplacian detector finds significant semantic valleys (accounts for lag-1 autocorrelation). LLM-free, one fixed configuration, no corpus-specific retuning.

## Results
> "On five BEIR benchmarks, SEISMOS consistently improves over fixed-length, recursive, and production semantic chunking baselines under one fixed configuration" (Abstract)
> "retrieves better-ranked evidence and yields more faithful answers at 15-23x lower preprocessing cost than production semantic chunkers" (Abstract, end-to-end RAG on LongBench)

## Rubric
A 2 · B 2 · C 2 · D 2 · E 2 — statistical chunking strategy with strong multi-benchmark evidence, MIT code, LLM-free, direct fit to `chunking_strategies`.

## Relevance for RAG-NIMBF
Benchmark against `recursive`/`token`/existing `semantic` (percentile) chunking; expressible (weekly fit check candidate).

## Status log
- 2026-12-14 screened
- 2026-12-14 impl-check: NIMBF missing, Blueprint missing

- 2026-12-21 fit → [[statistical-chunk-boundaries]]
