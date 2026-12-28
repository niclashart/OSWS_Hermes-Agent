---
id: arxiv-2612.33889
title: "Do RAG pipelines benefit from query-biased snippets?"
authors: [Jonathan J. Ross, Bevan Koopman, Guido Zuccon]
year: 2026
score: 7
rubric: {A: 2, B: 2, C: 0, D: 2, E: 1}
axis: [New-Techniques]
status: fit
gap: context-compression-selection
screened: 2026-12-25
source: https://arxiv.org/abs/2612.33889
pdf: https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.33889/paper.pdf
summary: https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.33889/summary.md
tags: [rag-radar, New-Techniques]
---
# Do RAG pipelines benefit from query-biased snippets?

**Axis:** [[New-Techniques]] · **Score:** 7/10 · [arXiv](https://arxiv.org/abs/2612.33889) · [PDF](https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.33889/paper.pdf)

## Core idea
Replaces the top-5 retrieved Wikipedia pages with extractive or abstractive query-biased snippets, or query-independent representations, and compares accuracy and query-time latency with the original pages.

## Results
> "no snippet method consistently improved answer accuracy over the original pages. Extractive snippets cut query-time latency by over 75%, but at substantially lower accuracy." (Sec. Conclusion)

> "A pre-computed section summary, by contrast, retains most of the pages’ accuracy at about a third of their latency." (Sec. Conclusion)

## Rubric
A 2 · B 2 · C 0 · D 2 · E 1 — new context-representation options; KILT-NQ and KILT-TriviaQA, three generators, full-page baseline; no code linked; open generator models; needs a context transformation component.

## Relevance for RAG-NIMBF
Not expressible: no context compression or summary index (gaps `context-compression-selection`, `ingestion-llm-enrichment`).

## Status log
- 2026-12-25 screened
- 2026-12-28 fit → [[context-compression-selection]]
