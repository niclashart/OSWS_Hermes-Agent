id: arxiv-2612.04967
title: "Diversity Is Measured, Not Assumed: Generating Memory Evaluations from Real Order Histories"
authors: [Mario Michael Krell, Ellen Ma, Sebastian Zuba, Marcus Yearwood (DoorDash)]
year: 2026
score: 7
rubric: {A: 2, B: 2, C: 2, D: 2, E: 1}
axis: [Datasets]
status: fit
gap: conversational-memory
screened: 2026-12-19
source: https://arxiv.org/abs/2612.04967
pdf: https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.04967/paper.pdf
summary: https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.04967/summary.md
tags: [rag-radar, Datasets]
---
# Diversity Is Measured, Not Assumed: Generating Memory Evaluations from Real Order Histories

**Axis:** [[Datasets]] · **Score:** 7/10 · [arXiv](https://arxiv.org/abs/2612.04967) · [PDF](https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.04967/paper.pdf)

## Core idea
PantryBenchGen: a pipeline that generates consumer-memory benchmark questions at scale from real order histories (Delivery Hero Recommendation Dataset), constrained by up to five semantic axes (memory type, lookup type, verb, noun, situation). Measures question diversity as variety (Vendi count), coverage, and complexity; unsupported questions become abstention/hallucination tests. Evaluates memory representations (Mem0, Letta) with a fixed reader to isolate memory quality from agent behavior.

## Results
> "On the Stockholm cohort, a Vendi count over sentence embeddings finds 7.6 distinct questions per 40 exported free draws, against 12.2 to 14.8 for constrained questions." (Abstract)

> "Across seven exported-content configurations, the one with the highest accuracy on answerable questions abstains correctly least often." (Sec. 6)

## Rubric
A 2 · B 2 · C 2 · D 2 · E 1 — A2: benchmark-generation pipeline with measurable diversity + abstention scoring (new for Datasets/Evaluation); B2: replicated across 3 LLM families and 3 cities, ablation on axis constraints; C2: pipeline + DHRD run + Mem0/Letta artifacts released; D2: cheap; E1: memory-representation evaluation and Vendi diversity metrics need a new adapter/metric, not a config value.

## Relevance for RAG-NIMBF
Methodology transfer: axis-constrained benchmark question generation + diversity measurement (Vendi) + abstention scoring could harden RAG-NIMBF's dataset adapters; not directly expressible today → gap backlog candidate.

## Status log
- 2026-12-19 screened

- 2026-12-21 fit → [[conversational-memory]]
