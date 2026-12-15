---
gap: query-routing
title: "Per-query routing among retrievers, workflows and corpora"
axis: New-Techniques
status: open
papers: 4
effort: L
first_seen: 2026-11-05
updated: 2026-12-15
tags: [rag-radar, gap, New-Techniques]
---
# Gap: Per-query routing among retrievers, workflows and corpora

**Axis:** [[New-Techniques]] · **Papers:** 4 · **Effort:** L · **Status:** open

## What RAG-NIMBF would need
- `retrieval_router: none | <router-model>` with `retrieval_router_pool: [<retrieval config A>, <retrieval config B>, …]` (sub-configs over existing retrieval axes); prompted-LLM router as baseline
- `query_router` axis (rule / none / LLM classifier) routing by query complexity to specialized workflows, plus set-level evidence supplementation / pruning
- Federated per-domain retrieval: `retrieval_federation: none | per-domain` with corpus-scope list, routing agent in front of the MCP agentic mode, `privacy_release_mask`
- Temporal routing: chunk `date` metadata, `temporal_routing`, `temporal_window: auto | fixed-span`, `date_aware_selection`; time-sensitive QA dataset adapter
- Metrics: routing accuracy and per-arm usage / cost

## Why not expressible today
A RAG-NIMBF matrix runs every retriever configuration as a separate grid point; nothing selects among configurations per query, there is no multi-corpus scoping, and retrieval axes have no metadata (date) filters.

## Evidence
| paper | screened | score | key result (verbatim quote, section) |
|---|---|---|---|
| [[arxiv-2611.05596]] | 2026-11-05 | 8 | "RAGCompass improves answer F1 by 28% relative to the best fixed retriever, and outperforms fusion baselines, three query-only routers, and a prompted 8B language model." (Abstract) |
| [[2611.35738]] | 2026-12-01 | 7 | "comprehensive experiments show that FARAG matches the answer quality of centralized agentic RAG while using about 35% fewer tokens per turn." (Abstract) |
| [[2611.39979]] | 2026-12-01 | 8 | "beats it [standard RAG] on 193 questions about six held-out entities (0.762 vs. 0.684, p=6.1e-5)" (Abstract) |
| [[2612.14550]] | 2026-12-10 | 8 | "ALEX outperforms the best baseline by 8.95 and 5.49 percentage points in accuracy" (Abstract) |

## Effort & dependencies
Large (~1–2+ weeks): multi-retriever fan-out touches the run loop and caching; temporal routing is ~1 week of metadata plumbing. Start with a prompted-LLM router over the existing grid values.

## Status log
- 2026-12-15 migrated from proposals/*/new-axis.md (4 papers)
