# WebSearchActions: Harnessing Site Search Endpoints for Agentic and Federated Search

Source: https://arxiv.org/abs/2612.26861 (v1, 2026-12-16, CC BY 4.0).

## Core idea
Uses schema.org `SearchAction` markup to discover websites' own search endpoints and query them for federated search, instead of relying only on a general web engine. Releases WebSearchActions: a registry of 7.94M declared endpoints (6.71M domains) from Web Data Commons 2024, plus a validated core of 130,484 working endpoints and a 586-query site-selection benchmark.

## Key results (verbatim)
- "on average, 64% of a site's own top-10 search results are missing from Brave web search restricted to that site" (Abstract; Sec. 4.3: 64%, 95% CI 56–71%, over 62 readable sites of 100 sampled)
- "an LLM reranker reaches an nDCG@10 of 0.669, while the word-matching baseline BM25 reaches only 0.276" (Abstract, site-selection benchmark)

## Rubric
A 1 · B 1 · C 2 · D 2 · E 0 — a new retrieval source (site-search federation), not expressible as a RAG-NIMBF axis value: requires a new retrieval provider that queries per-site endpoints and merges results; internal retrieval strategies (`similarity`/`mmr`) and managed adapters don't cover it. E=0 means it is logged, not pursued, despite genuine novelty for agentic search.

## Affected axis
Retrieval (new provider technique — outside current RAG-NIMBF capabilities).

## Relevance for RAG-NIMBF
Not expressible today: federated site-search endpoints are a new retrieval backend beyond `rag_system_adapter` adapters. Would go to the gap backlog at weekly fit check if it ever reaches >= 7.
