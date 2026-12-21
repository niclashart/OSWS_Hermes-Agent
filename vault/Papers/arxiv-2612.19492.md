---
id: arxiv-2612.19492
title: "Validate the Evaluator Before You Optimize: Scenario-Aware Diagnosis and Intervention for RAG-Based Software Systems (RAGLynx)"
authors: [Junyu Huo, Ziad Hamed]
year: 2026
score: 8
rubric: {A: 2, B: 2, C: 1, D: 1, E: 2}
axis: [Evaluation]
status: fit
gap: evaluation-run-protocols
screened: 2026-12-16
source: https://arxiv.org/abs/2612.19492
pdf: https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.19492/paper.pdf
summary: https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.19492/summary.md
tags: [rag-radar, Evaluation]
---
# RAGLynx: Validate the Evaluator Before You Optimize

**Axis:** [[Evaluation]] · **Score:** 8/10 · [arXiv](https://arxiv.org/abs/2612.19492) · [PDF](https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.19492/paper.pdf)

## Core idea
RAG evaluators are rarely validated. RAGLynx's calibrated evaluator reaches 90.7% correctness vs 66.3% (RAGChecker) and 46.0% (RAGAS) on a human-calibrated meta-evaluation; RAGAS drops to 11.7% on unanswerable queries. Diagnosis-guided intervention selection improves utility over fixed interventions.

## Results
> "the RAGLynx evaluator achieves 90.7% correctness compared to 66.3% for RAGChecker and 46.0% for RAGAS, with the largest gains on multiple-choice and unanswerable queries" (Abstract)

## Rubric
A 2 · B 2 · C 1 · D 1 · E 2 — direct Evaluation-axis evidence; anonymous replication package.

## Relevance for RAG-NIMBF
Direct evidence that RAGAS (`ragas_enabled`) is unreliable on unanswerable/multiple-choice queries — motivates evaluator-validation metrics in RAG-NIMBF.

## Status log
- 2026-12-16 screened

- 2026-12-21 fit → [[evaluation-run-protocols]]
