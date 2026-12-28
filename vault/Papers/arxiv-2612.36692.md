---
id: arxiv-2612.36692
title: "Title Anchors Help, Tested Co-occurrence Edges Do Not: A Component Analysis of LLM-Free Entity Graphs on Wikipedia Multi-Hop Benchmarks"
authors: ["Yawar Azad", "et al."]
year: 2026
score: 9
rubric: {A: 2, B: 2, C: 2, D: 2, E: 1}
axis: [Retrieval]
status: fit
gap: graph-retrieval
screened: 2026-12-24
source: https://arxiv.org/abs/2612.36692
pdf: https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.36692/paper.pdf
summary: https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.36692/summary.md
tags: [rag-radar, Retrieval]
---
# Title Anchors Help, Tested Co-occurrence Edges Do Not: A Component Analysis of LLM-Free Entity Graphs on Wikipedia Multi-Hop Benchmarks

**Axis:** [[Retrieval]] · **Score:** 9/10 · [arXiv](https://arxiv.org/abs/2612.36692) · [PDF](https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.36692/paper.pdf)

## Core idea
Component analysis of an LLM-free passage-entity graph (spaCy NER) walked with PPR from dense seeds. Title anchoring helps; entity-entity co-occurrence edges do not; no transfer to untitled news.

## Results
> "The walk raised macro Recall@5 from 70.3 to 80.4 (+10.08 points, 95% CI [9.23, 10.92]), with gains on every dataset" (Abstract)

> "With a 7B open reader, exact match rose from 34.2 to 40.6." (Abstract)

> "On news, the walk changed Recall@5 by -3.32 points and BM25 was strongest." (Abstract)

## Rubric
A 2 · B 2 · C 2 · D 2 · E 1 — LLM-free entity walk: +10 pp Recall@5 on titled corpora, not on news

## Relevance for RAG-NIMBF
Retrieval axis, graph retrieval gap; not expressible today.

## Status log
- 2026-12-24 screened
- 2026-12-28 fit → [[graph-retrieval]]
- 2026-12-28 impl-check: NIMBF missing, Blueprint missing
