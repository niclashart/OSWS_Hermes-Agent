---
id: hf-Yuanbao-Search_Yuanbao-Reranker-0.6B
title: "Yuanbao-Reranker-0.6B: Document-Grounded Synthesis and Preference Distillation for Text Reranking"
authors: [Hongyuan Xu, Dezhi Ye, Jiahao Cao, Jie Liu, Haijin Liang, Haibo Shi, Jin Ma]
year: 2026
score: 10
rubric: {A: 2, B: 2, C: 2, D: 2, E: 2}
axis: [Reranking]
status: proposed
screened: 2026-12-15
source: https://huggingface.co/Yuanbao-Search/Yuanbao-Reranker-0.6B
summary: https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/hf-Yuanbao-Search_Yuanbao-Reranker-0.6B/summary.md
tags: [rag-radar, Reranking]
---
# Yuanbao-Reranker-0.6B

**Axis:** [[Reranking]] · **Score:** 10/10 · [Model card](https://huggingface.co/Yuanbao-Search/Yuanbao-Reranker-0.6B) · [GitHub](https://github.com/Yuanbao-Search/Yuanbao-Reranker) · [mteb collection](https://huggingface.co/collections/Yuanbao-Search/yuanbao-reranker-6aeda9e8d327ee5c9b20c9d6)

## Core idea
0.6B reranker (596M params, apache-2.0) on the Qwen3 backbone, family 0.6B/4B/8B, 8,192-token context, scores in [0,1] for zh/en/multilingual/long-document/code retrieval. Trained via document-grounded synthesis (2.75M 1:3 ranking groups), difficulty-stratified negative mining, and bounded minimum-gap preference distillation; loadable as sentence-transformers `CrossEncoder` and in vLLM.

## Results
> "Across five comprehensive benchmark panels (CMTEB-R, MMTEB-R, BEIR, MLDR, and MTEB-Code), **Yuanbao-Reranker-0.6B** reaches **70.96 Avg.**, outperforming Qwen3-Reranker-0.6B (+3.64), jina-reranker-v3.5 (+2.78), and 1B–4B active-parameter baselines such as KaLM-Reranker-Large-R2 (69.73)." (Model card, Introduction)
> Table (5-panel avg): Qwen3-Reranker-0.6B 67.03 vs Yuanbao-0.6B 71.07 (+4.03); Qwen3-Reranker-4B 71.82 vs Yuanbao-4B 74.37; Qwen3-Reranker-8B 72.30 vs Yuanbao-8B 74.68.

## Rubric
A 2 · B 2 · C 2 · D 2 · E 2 — beats Qwen3-Reranker (a model RAG-NIMBF users run) at equal size; five benchmark panels with named baselines; apache-2.0, safetensors; 0.6B BF16 ≪ 24 GB VRAM; CrossEncoder-loadable → direct `reranker_models` slot value.

## Relevance for RAG-NIMBF
Ready-to-use axis value: `reranker_models: huggingface:Yuanbao-Search/Yuanbao-Reranker-0.6B`. Weekly fit-check candidate: compare against `huggingface:BAAI/bge-reranker-v2-m3` / Qwen3-Reranker baseline on one axis.

## Status log
- 2026-12-15 screened

- 2026-12-21 proposed → proposals/hf-Yuanbao-Search_Yuanbao-Reranker-0.6B/config.yaml
- 2026-12-21 impl-check: NIMBF exists, Blueprint missing
