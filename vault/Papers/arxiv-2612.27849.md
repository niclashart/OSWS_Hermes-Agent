---
id: arxiv-2612.27849
title: "Consensus-Anchored Expansion for Noise-Resilient Re-ranking"
authors: [Nischal Subedi, Cencheng Shen]
year: 2026
score: 9
rubric: {A: 2, B: 2, C: 2, D: 2, E: 1}
axis: [Retrieval]
status: fit
gap: hybrid-fusion
screened: 2026-12-18
source: https://arxiv.org/abs/2612.27849
pdf: https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.27849/paper.pdf
summary: https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.27849/summary.md
tags: [rag-radar, Retrieval]
---
# Consensus-Anchored Expansion for Noise-Resilient Re-ranking (AgreRank)

**Axis:** [[Retrieval]] · **Score:** 9/10 · [arXiv](https://arxiv.org/abs/2612.27849) · [PDF](https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.27849/paper.pdf)

## Core idea
Training-free re-ranking that seeds query expansion from documents where BM25 and dense retrieval agree (consensus anchors), then geometrically gates candidates that drift from the original query — improving the candidate pool before the cross-encoder without extra training.

## Results
> "AgreRank improves over Dense+CE by 3.4-5.7% and over RRF+CE by 3.7-5.6% … achieving nDCG@10 of 0.706 and 0.627 with a lightweight 33M-parameter cross-encoder." (Abstract)

## Rubric
A 2 · B 2 · C 2 · D 2 · E 1 — needs hybrid sparse-dense consensus + query expansion, not expressible in RAG-NIMBF internal adapter today.

## Relevance for RAG-NIMBF
Gap `hybrid-fusion`: sparse+dense joint candidate scoring and expansion are missing (`retrieval_strategy` = `similarity`/`mmr` only).

## Status log
- 2026-12-18 screened

- 2026-12-21 fit → [[hybrid-fusion]]
- 2026-12-21 impl-check: NIMBF partial, Blueprint partial
