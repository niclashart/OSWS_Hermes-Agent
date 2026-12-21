---
id: arxiv-2612.23682
title: "Faithful but Wrong: Romanized Code-Mixed Queries Break Retrieval While Faithfulness Metrics Barely Move"
authors: [Srinivasa Sai Chava]
year: 2026
score: 9
rubric: {A: 2, B: 2, C: 1, D: 2, E: 2}
axis: [Evaluation]
status: fit
gap: query-decomposition
screened: 2026-12-16
source: https://arxiv.org/abs/2612.23682
pdf: https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.23682/paper.pdf
summary: https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.23682/summary.md
tags: [rag-radar, Evaluation]
---
# Faithful but Wrong: Romanized Code-Mixed Queries Break Retrieval While Faithfulness Metrics Barely Move

**Axis:** [[Evaluation]] · **Score:** 9/10 · [arXiv](https://arxiv.org/abs/2612.23682) · [PDF](https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.23682/paper.pdf)

## Core idea
Romanized code-mixed queries break RAG retrieval (−0.1426 nDCG@10 vs English), and correctness falls 21.6 pp while faithfulness metrics barely move (−4.2 to −6.6 pp, groundedness −1.0 pp) — production monitoring misses the failure. Rank fusion over query variants closes 34.4% of the gap.

## Results
> "correctness falls 21.6 pp — but the metrics a production system watches barely move. Lexical groundedness does not change at all (-1.0 pp, p = 8.2×10⁻¹)" (Abstract)

## Rubric
A 2 · B 2 · C 1 · D 2 · E 2 — evaluation-axis finding with human-validated testbed; mitigation needs multi-query fusion.

## Relevance for RAG-NIMBF
Motivates answer-in-context custom metric beyond RAGAS faithfulness; fusion mitigation not expressible today.

## Status log
- 2026-12-16 screened

- 2026-12-21 fit → [[query-decomposition]]
- 2026-12-21 impl-check: NIMBF partial, Blueprint not-applicable
