---
id: arxiv-2612.50164
title: "Bool-SPLADE: Expanding the Logical Expressivity of Learned Sparse Retrieval"
authors: [Hua Chen, Ruoxuan Li]
year: 2026
score: 7
rubric: {A: 2, B: 2, C: 0, D: 2, E: 1}
axis: [Retrieval]
status: screened
screened: 2027-01-01
source: https://arxiv.org/abs/2612.50164
pdf: https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.50164/paper.pdf
summary: https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.50164/summary.md
tags: [rag-radar, Retrieval]
---
# Bool-SPLADE: Expanding the Logical Expressivity of Learned Sparse Retrieval

**Axis:** [[Retrieval]] · **Score:** 7/10 · [arXiv](https://arxiv.org/abs/2612.50164) · [PDF](https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.50164/paper.pdf)

## Core idea
A query-side parser on a frozen learned-sparse index scores AND/OR/NOT requirements separately instead of with one dot product.

## Results
> "structured execution of the same parse lifts all 9/9 backbones (mean nDCG@10 $0.434 \to 0.475$, vs. corpus-aligned flat BIO $0.434$)" (Abstract)

## Rubric
A 2 · B 2 · C 0 · D 2 · E 1 — new retrieval scoring; code only announced.

## Relevance for RAG-NIMBF
Learned sparse retrieval and structured scoring are not among the `retrieval_strategy` values.

## Status log
- 2027-01-01 screened
