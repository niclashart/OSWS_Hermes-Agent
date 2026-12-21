---
id: arxiv-2612.25729
title: "From general benchmarks to domain-specific retrieval: evaluating Bilge-embedding-1B and competing models on Turkish financial legislation"
authors: [Anonymous (single author)]
year: 2026
score: 7
rubric: {A: 2, B: 2, C: 1, D: 2, E: 2}
axis: [Datasets, Chunking]
status: fit
gap: misc-unclustered
screened: 2026-12-17
source: https://arxiv.org/abs/2612.25729
pdf: https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.25729/paper.pdf
summary: https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.25729/summary.md
tags: [rag-radar, Datasets, Chunking]
---
# TR-FinReg: Turkish financial legislation retrieval benchmark

**Axis:** [[Datasets]] · **Score:** 7/10 · [arXiv](https://arxiv.org/abs/2612.25729) · [PDF](https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.25729/paper.pdf)

## Core idea
TR-FinReg: 1,305 questions over 5,795 articles from 173 Turkish legal instruments. Shows general-benchmark embedding rankings do NOT transfer to the domain; also compares indexing units (article / 64–512-word windows / whole document) and reranking effects.

## Results
> "Qwen led Bilge by 10.4 points (95% instrument-clustered interval 8.6 to 12.2), reversing their order on a developer-reported general benchmark" (Abstract)
> "MaxP improves document Recall@1 for all ten embedding models... Qwen3-8B rises from 64.0 to 86.1" (Sec. 4.4)
> "Reranking narrowed the range of first-stage scores from 12.5 to 4.9 points on 500 questions" (Abstract)

## Rubric
A 2 · B 2 · C 1 · D 2 · E 2 — new domain benchmark + strong protocol (clustered CIs, 6 indexing configs); C=1 since dataset release link not confirmed in abstract; maps to `dataset.name` adapters and chunking axes.

## Relevance for RAG-NIMBF
Expressible via `hf-generic`/`csv` dataset adapters; indexing-unit findings support a chunking-strategy proposal under a word budget.

## Status log
- 2026-12-17 screened

- 2026-12-21 fit → [[misc-unclustered]]
