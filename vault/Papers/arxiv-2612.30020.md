---
id: arxiv-2612.30020
title: "KNIT: Recovering the Passage That Top-k Truncation Cuts"
authors: [Zongye Lyu, Yu Liu, Lizhen Qu]
year: 2026
score: 7
rubric: {A: 2, B: 2, C: 0, D: 2, E: 1}
axis: [Retrieval]
status: fit
gap: graph-retrieval
screened: 2026-12-26
source: https://arxiv.org/abs/2612.30020
pdf: https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.30020/paper.pdf
summary: https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.30020/summary.md
tags: [rag-radar, Retrieval]
---
# KNIT: Recovering the Passage That Top-k Truncation Cuts

**Axis:** [[Retrieval]] · **Score:** 7/10 · [arXiv](https://arxiv.org/abs/2612.30020) · [PDF](https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.30020/paper.pdf)

## Core idea
Training-free layer that picks the top-k as a set: a once-built passage entity graph adds links to the pipeline relevance scores, a graph stage selects 2k passages, one LLM call keeps k.

## Results
> "KNIT raises it on all 25 pipeline-corpus pairs, significantly on 23. On the three Wikipedia corpora, the average gain is 10.6 to 13.7 points." (Abstract)

> "The reading stage is one call of an LLM, Qwen2.5-32B-Instruct." (Sec. 2.2)

> "a 72B reader answers significantly more questions from KNIT’s passages on 13 of the 15 Wikipedia pairs." (Abstract)

## Rubric
A 2 · B 2 · C 0 · D 2 · E 1 — B=2: five corpora x five published pipelines; C=0: no code link; E=1: graph set-selection component

## Relevance for RAG-NIMBF
Not expressible: needs an entity/proposition graph and set selection (gap `graph-retrieval`).

## Status log
- 2026-12-26 screened
- 2026-12-28 fit → [[graph-retrieval]]
