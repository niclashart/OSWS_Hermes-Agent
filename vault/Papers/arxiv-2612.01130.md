---
id: arxiv-2612.01130
title: "Benchmarking Small Language Models for Legal Retrieval-Augmented Generation: Structural Validity, Citation Compliance, and Inference Efficiency"
authors: [Legal SLM benchmark team]
year: 2026
score: 7
rubric: {A: 2, B: 2, C: 1, D: 2, E: 2}
axis: [Generator, Evaluation, Prompting]
status: proposed
screened: 2026-12-03
source: https://arxiv.org/abs/2612.01130
pdf: https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.01130/paper.pdf
summary: https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.01130/summary.md
tags: [rag-radar, Generator]
---
# SLM Benchmarking for Legal RAG

**Axis:** [[Generator]] · **Score:** 7/10 · [arXiv](https://arxiv.org/abs/2612.01130) · [PDF](https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.01130/paper.pdf)

## Core idea
Five SLMs in a local legal RAG pipeline (BM25 over FIRE 2019 AILA, llama.cpp); structural usability, citation-grounded response rate, citation precision, throughput as separate metrics.

## Results
> "Qwen2.5-1.5B achieved a structural usability rate of 1.00 but a citation-grounded response rate of 0.16." (Abstract)

> "Phi-3 Mini Q4 had the highest citation-grounded response rate (0.38) but the greatest mean time to first token (69.11 s)." (Abstract)

## Rubric
A 2 · B 2 · C 1 · D 2 · E 2 — Ollama SLMs + `cited` template + new citation metric.

## Relevance for RAG-NIMBF
Expressible experiment: `llm_models` (Ollama SLMs), `prompt_templates: [cited]`, citation-grounded rate as custom metric over gold docs.

## Status log
- 2026-12-03 screened
- 2026-12-07 fit-check: proposed
