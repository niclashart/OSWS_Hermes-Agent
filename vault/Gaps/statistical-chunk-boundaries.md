---
gap: statistical-chunk-boundaries
title: "Statistical / signal-based chunk boundary detection beyond semantic breakpoint thresholds"
axis: Chunking
status: open
papers: 1
effort: S
first_seen: 2026-12-14
updated: 2026-12-21
tags: [rag-radar, gap, Chunking]
---
# Gap: Statistical / signal-based chunk boundary detection beyond semantic breakpoint thresholds

**Axis:** [[Chunking]] · **Papers:** 1 · **Effort:** S · **Status:** open

## What RAG-NIMBF would need
- New `chunking_strategy` value (e.g. `signal_laplacian`) implementing variance-normalized discrete-Laplacian valley detection on consecutive sentence-embedding cosine similarities, with lag-1 autocorrelation correction
- Strategy-specific knob(s) for the significance level; reuse of the configured `embedding_model`

## Why not expressible today
`semantic` chunking exists with `semantic_breakpoint_type` / `semantic_breakpoint_amount` (nimbf-capabilities.md), but the paper's detector is a different boundary criterion, not a parametrisation of those breakpoint types.

## Evidence
| paper | screened | score | key result (verbatim quote, section) |
|---|---|---|---|
| [[arxiv-2612.17483]] | 2026-12-14 | 10 | "On five BEIR benchmarks, SEISMOS consistently improves over fixed-length, recursive, and production semantic chunking baselines under one fixed configuration" (Abstract) |

## Effort & dependencies
Small: one new chunker class (MIT reference code at github.com/SEISMOS-sc/SEISMOS-sc) plus registry entry.

## Status log
- 2026-12-21 opened from [[arxiv-2612.17483]]
