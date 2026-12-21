---
id: hf-Yuanbao-Search_Yuanbao-Reranker-4B
title: "Yuanbao-Reranker-4B: Document-Grounded Synthesis and Preference Distillation for Text Reranking"
authors: [Yuanbao-Search]
year: 2026
score: 9
rubric: {A: 2, B: 2, C: 2, D: 1, E: 2}
axis: [Reranking]
status: proposed
screened: 2026-12-17
source: https://huggingface.co/Yuanbao-Search/Yuanbao-Reranker-4B
summary: https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/hf-Yuanbao-Search_Yuanbao-Reranker-4B/summary.md
tags: [rag-radar, Reranking]
---
# Yuanbao-Reranker-4B

**Axis:** [[Reranking]] · **Score:** 9/10 · [Model card](https://huggingface.co/Yuanbao-Search/Yuanbao-Reranker-4B) · [GitHub](https://github.com/Yuanbao-Search/Yuanbao-Reranker)

## Core idea
4B Qwen3-based reranker, 8,192-token context, [0,1] scores for zh/en/multilingual/long-doc/code. Document-grounded synthesis (2.75M groups) + bounded minimum-gap preference distillation + Adaptive LERP merging.

## Results
> "reaches **73.63 Avg.**, improving over Qwen3-Reranker-4B (72.13) by 1.50 points... and surpassing the Qwen3-Reranker-8B teacher (72.68) by 0.95 points" (Model card, five panels CMTEB-R/MMTEB-R/BEIR/MLDR/MTEB-Code)

## Rubric
A 2 · B 2 · C 2 · D 1 · E 2 — beats Qwen3-Reranker-4B and the 8B teacher; apache-2.0; 4B BF16 near 24 GB edge; CrossEncoder-loadable → `reranker_models` value.

## Relevance for RAG-NIMBF
Ready-to-use axis value: `reranker_models: huggingface:Yuanbao-Search/Yuanbao-Reranker-4B`. Weekly fit-check candidate vs current default reranker.

## Status log
- 2026-12-17 screened

- 2026-12-21 proposed → proposals/hf-Yuanbao-Search_Yuanbao-Reranker-4B/config.yaml
- 2026-12-21 impl-check: NIMBF exists, Blueprint missing
