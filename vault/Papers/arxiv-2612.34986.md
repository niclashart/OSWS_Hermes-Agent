---
id: arxiv-2612.34986
title: "Rashomon Recall: What Makes a Memory System Win, Architecture or Benchmark?"
authors: [Deepesh Sonar, et al.]
year: 2026
score: 8
rubric: {A: 2, B: 2, C: 2, D: 2, E: 0}
axis: [Evaluation]
status: fit
gap: conversational-memory
screened: 2026-12-25
source: https://arxiv.org/abs/2612.34986
pdf: https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.34986/paper.pdf
summary: https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.34986/summary.md
tags: [rag-radar, Evaluation]
---
# Rashomon Recall: What Makes a Memory System Win, Architecture or Benchmark?

**Axis:** [[Evaluation]] · **Score:** 8/10 · [arXiv](https://arxiv.org/abs/2612.34986) · [PDF](https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.34986/paper.pdf)

## Core idea
The paper takes apart one conversational memory (ICE) and one test (LSREP, which re-asks questions as history grows against changing keys) to separate architecture effects from benchmark effects. It splits failures into not found, not kept and misread.

## Results
> "With a 2,000-token memory, plain vector search with dates is 11.1 points ahead of ICE, a memory we built, on LongMemEval, and ICE is 17.4 points ahead on six people's real chat histories" (Sec. Abstract)

> "on long real chats at a 2,000-token budget one part carries ICE's lead, a reranker" (Sec. Abstract)

## Rubric
A 2 · B 2 · C 2 · D 2 · E 0 — new replay evaluation protocol; three public benchmarks plus 19 histories, five memories; released harness, Apache-2.0 repository; local models (Qwen3 0.6B embedder/reranker, Gemma 4 E4B); conversational replay needs a new harness.

## Relevance for RAG-NIMBF
Not expressible: no multi-turn/memory evaluation (gaps `conversational-memory`, `evaluation-run-protocols`).

## Status log
- 2026-12-25 screened
- 2026-12-28 fit → [[conversational-memory]]
