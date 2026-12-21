---
id: arxiv-2612.18709
title: "R3Trace: Inspectable Long-Context Reasoning with Evidence Attribution"
authors: [Michael Theologitis, Brooke Fisher]
year: 2026
score: 9
rubric: {A: 2, B: 2, C: 2, D: 2, E: 1}
axis: [New-Techniques, Evaluation]
status: fit
gap: context-compression-selection
screened: 2026-12-14
source: https://arxiv.org/abs/2612.18709
pdf: https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.18709/paper.pdf
summary: https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.18709/summary.md
tags: [rag-radar, New-Techniques]
---
# R3Trace: Inspectable Long-Context Reasoning with Evidence Attribution

**Axis:** [[New-Techniques]] · **Score:** 9/10 · [arXiv](https://arxiv.org/abs/2612.18709) · [PDF](https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.18709/paper.pdf) · [Code (MIT)](https://github.com/michaeltheologitis/r3trace)

## Core idea
QA over ~1.4M-token corpora via hierarchical context organization (iterative summarization rounds) plus multi-stage evidence attribution: each intermediate artifact stores supporting source quotes and dependencies, enabling recursive tracing of answers back to source passages via a dependency graph.

## Results
> "R3Trace improves over the strongest baselines by an average relative gain of 20% in answer accuracy, 12% in evidence F1, and 28% in evidence recall, all while remaining inspectable" (Abstract)
> "increasing the number of summarization rounds from one to two substantially improves the score (from 0.30±0.15 to 0.75±0.13)" (App. D, Gemma-4-26B-A4B)

## Rubric
A 2 · B 2 · C 2 · D 2 · E 1 — system-level pipeline, not a single config value; evidence F1/recall metrics could map to custom metrics.

## Relevance for RAG-NIMBF
Needs new RAG-System adapter value (hierarchical summarization chain) + evidence-attribution metrics → new-axis.md candidate.

## Status log
- 2026-12-14 screened
- 2026-12-14 impl-check: NIMBF partial, Blueprint missing

- 2026-12-21 fit → [[context-compression-selection]]
