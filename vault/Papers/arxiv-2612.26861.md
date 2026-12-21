---
id: arxiv-2612.26861
title: "WebSearchActions: Harnessing Site Search Endpoints for Agentic and Federated Search"
authors: [Unknown]
year: 2026
score: 6
rubric: {A: 1, B: 1, C: 2, D: 2, E: 0}
axis: [Retrieval]
status: rejected
screened: 2026-12-17
source: https://arxiv.org/abs/2612.26861
summary: https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.26861/summary.md
tags: [rag-radar, Retrieval]
---
# WebSearchActions

**Axis:** [[Retrieval]] · **Score:** 6/10 · [arXiv](https://arxiv.org/abs/2612.26861)

## Core idea
Schema.org `SearchAction` markup as a discovery source for per-site search endpoints → federated search over the open web. Registry of 7.94M declared endpoints, 130,484 validated; site-selection benchmark with 586 queries.

## Results
> "on average, 64% of a site's own top-10 search results are missing from Brave web search restricted to that site" (Abstract)
> "an LLM reranker reaches an nDCG@10 of 0.669, while the word-matching baseline BM25 reaches only 0.276" (Abstract)

## Rubric
A 1 · B 1 · C 2 · D 2 · E 0 — genuinely novel federated-search source, but E=0: needs a new retrieval provider (per-site endpoint querying + result merging) that no RAG-NIMBF axis can express; below threshold.

## Relevance for RAG-NIMBF
Not expressible today — would be a gap-backlog candidate (federated site-search retrieval provider) if revisited.

## Status log
- 2026-12-17 screened

- 2026-12-21 rejected: score 6 < threshold 7, federated site search not a RAG-NIMBF axis
