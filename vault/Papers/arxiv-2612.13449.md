---
id: arxiv-2612.13449
title: "Noesis: Enterprise Knowledge Retrieval Without Confabulation -- Conversations, Cross-Domain Synthesis, and Numerical Reasoning at Any Model Scale"
authors: [see arXiv]
year: 2026
score: 8
rubric: {A: 2, B: 2, C: 1, D: 2, E: 1}
axis: [Evaluation]
status: fit
gap: grounding-abstention-metrics
screened: 2026-12-09
source: https://arxiv.org/abs/2612.13449
pdf: https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.13449/paper.pdf
summary: https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.13449/summary.md
tags: [rag-radar, Evaluation]
---
# Noesis: Enterprise Knowledge Retrieval Without Confabulation -- Conversations, Cross-Domain Synthesis, and Numerical Reasoning at Any Model Scale

**Axis:** [[Evaluation]] · **Score:** 8/10 · [arXiv](https://arxiv.org/abs/2612.13449) · [PDF](https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.13449/paper.pdf)

## Core idea
Evaluation paper for Noesis, a production deterministic-first retrieval system, across four enterprise regimes (multi-turn conversation, cross-domain synthesis, numerical reasoning, grounded single-shot work). The system itself is not described; the contribution is five published evaluation instruments plus measurements on seven domains with fully local models.

## Results
> "On two held-out corpora never seen before -- enterprise SEC filings and research papers -- the same 4B production system reaches 83.3% correct-or-partial, roughly nine times the bare 4B (9.2%) and 6.3 points above flat top-10 retrieval on the same model, with zero confabulated values." (Abstract)

## Rubric
A 2 · B 2 · C 1 · D 2 · E 1 — A2 deterministic-first grounded retrieval + verifiability metric are new RAG techniques; B2 five batteries, seven domains, hand-judged gold answers; C1 evaluation batteries published, system proprietary; D2 all models local (4B-35B class); E1 the system itself is not benchmarkable, but the verifiability metric and certification protocol are portable Evaluation candidates.

## Relevance for RAG-NIMBF
The deterministic-first architecture is closed (patent pending) and needs its own adapter → New-Techniques. The verifiability metric ('share of correct answers whose every number is traceable to source') is implementable as a RAG-NIMBF custom metric; the golden-answer certification protocol fits the Evaluation/Datasets axes.

## Status log
- 2026-12-09 screened
- 2026-12-15 gap → [[grounding-abstention-metrics]]
