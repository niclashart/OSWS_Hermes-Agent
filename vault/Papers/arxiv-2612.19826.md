---
id: arxiv-2612.19826
title: "Similar but Not Asserted: RELEVER, a Benchmark for Relation Evidence Retrieval"
authors: [Eyal Stolov, Yoav Goldberg, Oren Glickman]
year: 2026
score: 8
rubric: {A: 2, B: 2, C: 2, D: 2, E: 2}
axis: [Datasets, Evaluation]
status: fit
gap: misc-unclustered
screened: 2026-12-15
source: https://arxiv.org/abs/2612.19826
pdf: https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.19826/paper.pdf
summary: https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.19826/summary.md
tags: [rag-radar, Datasets]
---
# Similar but Not Asserted: RELEVER, a Benchmark for Relation Evidence Retrieval

**Axis:** [[Datasets]] · **Score:** 8/10 · [arXiv](https://arxiv.org/abs/2612.19826) · [PDF](https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.19826/paper.pdf)

## Core idea
Benchmark for relation evidence retrieval: retrieve all paragraphs explicitly asserting a target relation between an entity type and an anchor entity, filtering superficially similar distractors (wrong relation, wrong entities, background mentions). 1,100 queries, 1.08M Wikipedia paragraphs, 2.24M judged pairs, CC-BY 4.0, code/data public.

## Results
> "Evaluating 18 competitive retrievers and 10 rerankers reveals a severe performance ceiling, where the top retriever, ColBERTv2, achieves a Precision@R of only 0.245, while general retrieval leaderboards fail to predict task performance." (Abstract)

## Rubric
A 2 · B 2 · C 2 · D 2 · E 2 — new evaluation/dataset axis; 28 systems with human-validated judgments; public code (github.com/airbagdeer/Relever) + data (HF deer2222/RELEVER) under CC-BY; CPU-feasible retrieval eval; loads via jsonl-shared/hf-generic.

## Relevance for RAG-NIMBF
Datasets axis value: `dataset.name: jsonl-shared` + `corpus_path` to the paragraph corpus, queries as questions, gold passages for `custom_retrieval_metrics_mode: gold_doc` (Precision@R). Also a stress test showing leaderboard rank ≠ downstream evidence quality.

## Status log
- 2026-12-15 screened

- 2026-12-21 fit → [[misc-unclustered]]
