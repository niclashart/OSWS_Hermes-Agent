---
id: arxiv-2612.36907
title: "HighwayRAG: Compiling Entity-Mediated Walks into a Passage Graph for Millisecond Multi-Hop Retrieval"
authors: ["Shuning Tang", "et al."]
year: 2026
score: 7
rubric: {A: 2, B: 2, C: 0, D: 2, E: 1}
axis: [Retrieval]
status: fit
gap: graph-retrieval
screened: 2026-12-24
source: https://arxiv.org/abs/2612.36907
pdf: https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.36907/paper.pdf
summary: https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.36907/summary.md
tags: [rag-radar, Retrieval]
---
# HighwayRAG: Compiling Entity-Mediated Walks into a Passage Graph for Millisecond Multi-Hop Retrieval

**Axis:** [[Retrieval]] · **Score:** 7/10 · [arXiv](https://arxiv.org/abs/2612.36907) · [PDF](https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.36907/paper.pdf)

## Core idea
Entity-mediated Personalized PageRank walks are compiled offline into weighted passage-to-passage edges. Online: dense seeding, few propagation steps, fusion with dense and BM25 candidates.

## Results
> "Controlled experiments on MuSiQue show a 13.3-fold propagation-module speedup over original-graph PPR with nearly unchanged coverage." (Abstract)

> "HighwayRAG (DG) achieves the highest average answer F1 of 61.83, compared with 60.33 for PropRAG and 59.80 for LinearRAG" (Sec. 5.4)

## Rubric
A 2 · B 2 · C 0 · D 2 · E 1 — offline-compiled passage graph, cheap online graph retrieval

## Relevance for RAG-NIMBF
Retrieval axis, graph retrieval gap; not expressible today.

## Status log
- 2026-12-24 screened
- 2026-12-28 fit → [[graph-retrieval]]
