---
id: arxiv-2612.40094
title: "What Matters Under a Token Budget? An Empirical Study of Conversational Memory Retrieval"
authors: [Keerthi Koneru, Sheethal Kumar, Ramesh Radhakrishnan]
year: 2026
score: 7
rubric: {A: 1, B: 2, C: 0, D: 2, E: 2}
axis: [Reranking]
status: proposed
screened: 2026-12-26
source: https://arxiv.org/abs/2612.40094
pdf: https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.40094/paper.pdf
summary: https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.40094/summary.md
tags: [rag-radar, Reranking]
---
# What Matters Under a Token Budget? An Empirical Study of Conversational Memory Retrieval

**Axis:** [[Reranking]] · **Score:** 7/10 · [arXiv](https://arxiv.org/abs/2612.40094) · [PDF](https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.40094/paper.pdf)

## Core idea
Empirical study of conversational memory retrieval under 512–8192 token history budgets: candidate pool size, cross-encoder reranking (zero-shot vs fine-tuned) and memory representation.

## Results
> "cross-encoder reranking of a hybrid top-50 candidate pool improves answer accuracy over selection from the full hybrid ranking by 22.6 percentage points (pp) on LongMemEval ($n=84$) and 11.0 pp on LoCoMo ($n=200$)" (Abstract)

> "post hoc expansion to top-100 improves accuracy from 60.0% to 66.0% and budget utilization from 76.7% to 99.8%." (Abstract)

> "The fine-tuned system has no observed accuracy advantage over zero-shot in any of the four conditions." (Abstract)

## Rubric
A 1 · B 2 · C 0 · D 2 · E 2 — B=2: LongMemEval and LoCoMo vs hybrid ranking and Mem0; C=0: no code link; E=2: reranker plus candidate-pool config

## Relevance for RAG-NIMBF
Partly expressible: `retrieval_strategy: hybrid`, `retrieval_fetch_k`, `reranker_model: huggingface:cross-encoder/ms-marco-MiniLM-L-6-v2`. Token-budget selection (gap `context-compression-selection`) and LongMemEval/LoCoMo are not covered.

## Status log
- 2026-12-26 screened
- 2026-12-28 proposed: proposals/arxiv-2612.40094/config.yaml
