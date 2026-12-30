---
id: arxiv-2612.45681
title: "TitleBridge: Recovering Missing Documents for Two-Hop Retrieval with Title Mentions"
score: 8
date: 2026-12-30
source: https://arxiv.org/abs/2612.45681
---

# TitleBridge: Recovering Missing Documents for Two-Hop Retrieval with Title Mentions — Score 8/10

## Core idea
Scans the top three hybrid-retrieval results for exact page titles, reranks the linked pages by bidirectional title mentions and reserves up to two of ten output slots for them. No training, generative model, NER or graph propagation; requires canonical page titles.

## Key results (verbatim)
> "TitleBridge improves complete document retrieval at ten over an in-pool title reranker by 5.80 percentage points" (Abstract; MuSiQue, 2,363 questions)

> "complete supporting-paragraph coverage rises from 17.22% to 23.15%" (Abstract)

> "a reader taking only five passages sees none of its replacements" (Sec. IV-D)

## Rubric
A 2 · B 2 · C 1 · D 2 · E 1
- A: new retrieval expansion option
- B: MuSiQue and HotpotQA, named baselines, bootstrap intervals
- C: code repo github.com/YxRicardo/TitleBridge, no license stated
- D: 2.63 ms post-processing, no generative model
- E: new post-retrieval component; needs document titles

## Affected axis
Retrieval

Code: https://github.com/YxRicardo/TitleBridge
