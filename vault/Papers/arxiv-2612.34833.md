---
id: arxiv-2612.34833
title: "When Retrieval Becomes Authority: Measuring and Mitigating Epistemic Drift in Retrieval-Augmented Generation"
authors: [Emanuela Gallinelli, Federico Emre Gualano, Fabio Massimo Zanzotto]
year: 2026
score: 7
rubric: {A: 2, B: 1, C: 0, D: 2, E: 2}
axis: [Prompting]
status: rejected
screened: 2026-12-25
source: https://arxiv.org/abs/2612.34833
pdf: https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.34833/paper.pdf
summary: https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.34833/summary.md
tags: [rag-radar, Prompting]
---
# When Retrieval Becomes Authority: Measuring and Mitigating Epistemic Drift in Retrieval-Augmented Generation

**Axis:** [[Prompting]] · **Score:** 7/10 · [arXiv](https://arxiv.org/abs/2612.34833) · [PDF](https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.34833/paper.pdf)

## Core idea
Defines retrieval-induced epistemic drift: unreliable retrieved content becomes the model's own conclusion. Shielded RAG is one system instruction to attribute claims and check them against established consensus. The authors call the results preliminary.

## Results
> "contaminated retrieval lowers factuality (0.84 to 0.55) and pushes 46 of 90 answers into false balance or endorsement" (Sec. Abstract)

> "It removes all high-endorsement outputs (46/90 to 0/90) and recovers most of the lost factuality (0.77), but slightly lowers factuality on the system that resisted contamination." (Sec. Abstract)

## Rubric
A 2 · B 1 · C 0 · D 2 · E 2 — new prompt instruction; 30 Italian questions, three commercial assistants, no multi-dataset test; release announced, no link in the source; prompt only; addable as `prompt_template`.

## Relevance for RAG-NIMBF
Partly: a new `prompt_template` value would be needed (not among the supported ones); poisoned-corpus testing is gap `robustness-poisoning`.

## Status log
- 2026-12-25 screened
- 2026-12-28 rejected: preliminary evidence (30 Italian questions, commercial assistants); new prompt would also need a poisoned corpus to test
