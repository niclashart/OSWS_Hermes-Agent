---
gap: index-update-evaluation
title: "Index-update / revision-churn evaluation"
axis: Chunking
status: open
papers: 2
effort: M
first_seen: 2026-10-23
updated: 2026-12-15
tags: [rag-radar, gap, Chunking]
---
# Gap: Index-update / revision-churn evaluation

**Axis:** [[Chunking]] · **Papers:** 2 · **Effort:** M · **Status:** open

## What RAG-NIMBF would need
- Chunking value `content-defined` (+ `cdc_min_chunk_tokens`, `cdc_max_chunk_tokens`)
- `update_eval_mode: off | revision-pairs` with `update_eval_corpus` (revision-pair dataset loader)
- Previous-version embedding-input cache keyed by byte-identical chunk text; metric `recompute_fraction` next to nDCG/recall
- Regression rerun protocol after a corpus update (request reuse keyed on corpus version / config hash) — see also [[evaluation-run-protocols]]

## Why not expressible today
RAG-NIMBF evaluates chunking on a static index only; there is no revision-pair ingestion, no previous-version cache and no update-cost metric.

## Evidence
| paper | screened | score | key result (verbatim quote, section) |
|---|---|---|---|
| [[arxiv-2610.31019]] | 2026-10-23 | 8 | "fixed-size chunking recomputes 57–68% of its full new-version embedding-input workload, recursive chunking 38–56%, and content-defined chunking 43–54% ... while at these parameters mean evidence recall under a fixed 2048-token retrieval budget differs by less than two percentage points within either language" (Abstract) |
| [[2612.14597]] | 2026-12-10 | 9 | "saved 81 of 172 post-update generations (47.1%) and recovered all 11 archived regressions" (Abstract) |

## Effort & dependencies
Medium (~1–2 weeks): CDC value ~1–2 days (wrap Steadlith); revision-pair ingestion, cache lifecycle across stages and metric wiring are the bulk. No framework redesign.

## Status log
- 2026-12-15 migrated from proposals/*/new-axis.md (2 papers)
