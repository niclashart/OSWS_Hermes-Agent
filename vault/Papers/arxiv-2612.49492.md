---
id: arxiv-2612.49492
title: "GainRank: Marginal-Gain Reranking for Deep-Research Agents"
authors: [Haodong Chen, Shuai Wang, Shengyao Zhuang, Guido Zuccon, Teerapong Leelanupab]
year: 2026
score: 7
rubric: {A: 2, B: 2, C: 0, D: 2, E: 1}
axis: [Reranking]
status: screened
screened: 2027-01-01
source: https://arxiv.org/abs/2612.49492
pdf: https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.49492/paper.pdf
summary: https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.49492/summary.md
tags: [rag-radar, Reranking]
---
# GainRank: Marginal-Gain Reranking for Deep-Research Agents

**Axis:** [[Reranking]] · **Score:** 7/10 · [arXiv](https://arxiv.org/abs/2612.49492) · [PDF](https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.49492/paper.pdf)

## Core idea
A compact cross-encoder scores candidates by what they add beyond the documents an agent has already visited.

## Results
> "GainRank improves answer accuracy over no reranking by an average of 7.0 percentage points on InfoSeek-Eval and 8.0 points on BrowseComp-Plus" (Abstract)

## Rubric
A 2 · B 2 · C 0 · D 2 · E 1 — new reranking signal; needs visit history.

## Relevance for RAG-NIMBF
`reranker_model` has no history input; a new reranker interface would be needed.

## Status log
- 2027-01-01 screened
