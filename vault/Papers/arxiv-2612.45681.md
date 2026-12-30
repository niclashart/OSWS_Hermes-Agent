---
id: arxiv-2612.45681
title: "TitleBridge: Recovering Missing Documents for Two-Hop Retrieval with Title Mentions"
authors: [Xiao Yue]
year: 2026
score: 8
rubric: {A: 2, B: 2, C: 1, D: 2, E: 1}
axis: [Retrieval]
status: screened
screened: 2026-12-30
source: https://arxiv.org/abs/2612.45681
pdf: https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.45681/paper.pdf
summary: https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.45681/summary.md
tags: [rag-radar, Retrieval]
---
# TitleBridge: Recovering Missing Documents for Two-Hop Retrieval with Title Mentions

**Axis:** [[Retrieval]] · **Score:** 8/10 · [arXiv](https://arxiv.org/abs/2612.45681) · [PDF](https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.45681/paper.pdf)

## Core idea
Scans the top three hybrid-retrieval results for exact page titles, reranks the linked pages by bidirectional title mentions and reserves up to two of ten output slots for them. No training, generative model, NER or graph propagation; requires canonical page titles.

## Results
> "TitleBridge improves complete document retrieval at ten over an in-pool title reranker by 5.80 percentage points" (Abstract; MuSiQue, 2,363 questions)

> "complete supporting-paragraph coverage rises from 17.22% to 23.15%" (Abstract)

> "a reader taking only five passages sees none of its replacements" (Sec. IV-D)

## Rubric
A 2 · B 2 · C 1 · D 2 · E 1 — A: new retrieval expansion option; B: MuSiQue and HotpotQA, named baselines, bootstrap intervals; C: code repo github.com/YxRicardo/TitleBridge, no license stated; D: 2.63 ms post-processing, no generative model; E: new post-retrieval component; needs document titles

## Relevance for RAG-NIMBF
Title-expansion step after `retrieval_strategy: hybrid`; not expressible with current keys.

## Status log
- 2026-12-30 screened
