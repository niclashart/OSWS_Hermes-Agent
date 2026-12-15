---
id: arxiv-2612.12984
title: "Biolab at TREC 2026 RAG Track: Evidence Preparation and Generator Choice After Retrieval"
authors: [see arXiv]
year: 2026
score: 8
rubric: {A: 2, B: 2, C: 1, D: 2, E: 1}
axis: [Evaluation]
status: screened
gap: context-compression-selection
screened: 2026-12-09
source: https://arxiv.org/abs/2612.12984
pdf: https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.12984/paper.pdf
summary: https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.12984/summary.md
tags: [rag-radar, Evaluation]
---
# Biolab at TREC 2026 RAG Track: Evidence Preparation and Generator Choice After Retrieval

**Axis:** [[Evaluation]] · **Score:** 8/10 · [arXiv](https://arxiv.org/abs/2612.12984) · [PDF](https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.12984/paper.pdf)

## Core idea
TREC RAG 2026 system paper: with retrieval and reranking fixed, crosses two generators (frontier API vs Gemma 4 31B) with two context inputs (reranked documents vs claims extracted from them). Answering from extracted claims is preferred with either generator, but claim extraction does not compensate for a weaker generator.

## Results
> "With either generator the answer written from claims is preferred, by a similar margin, but claims do not make up for the weaker generator: GPT-5.6 Terra on documents beats Gemma 4 31B on claims on 116 of 119 narratives." (Abstract)

## Rubric
A 2 · B 2 · C 1 · D 2 · E 1 — A2 context preparation (claim extraction) as an explicit pipeline stage is a new technique; B2 119 narratives pairwise LLM-judged plus NIST nugget coverage; C1 code promised on GitHub, license unclear; D1 frontier-API run is the winner, 31B needs >24 GB; E1 claim extraction from retrieved context is not a RAG-NIMBF axis value.

## Relevance for RAG-NIMBF
Context compression / claim extraction before generation is explicitly listed as not expressible in RAG-NIMBF → New-Techniques (new config key for a context-preparation stage between reranker and generator). The finding is a useful baseline design rule: generator capacity dominates context preparation.

## Status log
- 2026-12-09 screened
- 2026-12-15 gap → [[context-compression-selection]]
