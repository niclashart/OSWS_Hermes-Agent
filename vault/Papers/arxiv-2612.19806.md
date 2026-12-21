---
id: arxiv-2612.19806
title: "Near-Miss Context Contamination and Language-Asymmetric Evidence Arbitration in LLMs"
authors: [Jebish Purbey, Sanjeeb Prasad Panday, Barnnita Shrestha, Bikash Balami, Aakash Pandey, Bibek Khanal]
year: 2026
score: 8
rubric: {A: 2, B: 2, C: 1, D: 2, E: 1}
axis: [Evaluation]
status: fit
gap: robustness-poisoning
screened: 2026-12-15
source: https://arxiv.org/abs/2612.19806
pdf: https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.19806/paper.pdf
summary: https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.19806/summary.md
tags: [rag-radar, Evaluation]
---
# Near-Miss Context Contamination and Language-Asymmetric Evidence Arbitration in LLMs

**Axis:** [[Evaluation]] · **Score:** 8/10 · [arXiv](https://arxiv.org/abs/2612.19806) · [PDF](https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.19806/paper.pdf)

## Core idea
Generator-side robustness evaluation: true but wrong-entity "near-miss" context raises distractor adoption even without contradiction; in conflicting English vs local-language evidence, preference is model-family dependent and evidence labeled "English" is systematically over-trusted.

## Results
> "Across Mintaka and PopQA, this context raises distractor adoption before any direct contradiction is introduced, and the effect persists across every tested model and language." (Abstract)
> "we find that evidence labeled as English is over-trusted, with 95% bootstrap confidence intervals excluding zero across all 16 model-language pairs." (Abstract)

## Rubric
A 2 · B 2 · C 1 · D 2 · E 1 — new robustness evaluation protocol; Mintaka+PopQA, five contamination conditions, label-only controls with bootstrap CIs; no code released; hosted-API feasible; distractor-adoption metric implementable as NIMBF custom metric but corpus construction is new work.

## Relevance for RAG-NIMBF
Evaluation axis: "near-miss distractor adoption rate" as a `custom_metrics` addition (entity-match between answer and near-neighbor distractor context); multilingual conflicting-evidence evaluation needs a new dataset adapter + prompt template.

## Status log
- 2026-12-15 screened

- 2026-12-21 fit → [[robustness-poisoning]]
