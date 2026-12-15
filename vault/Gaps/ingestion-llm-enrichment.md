---
gap: ingestion-llm-enrichment
title: "Learned / LLM-assisted ingestion: contextual prefixes, supervised chunking, compiled corpora"
axis: Chunking
status: open
papers: 3
effort: M
first_seen: 2026-10-28
updated: 2026-12-15
tags: [rag-radar, gap, Chunking]
---
# Gap: Learned / LLM-assisted ingestion: contextual prefixes, supervised chunking, compiled corpora

**Axis:** [[Chunking]] · **Papers:** 3 · **Effort:** M · **Status:** open

## What RAG-NIMBF would need
- Ingestion hook in the internal adapter: `ingestion_contextualizer: none | contextual_prefix` (generator model + prompt; prefixes stored with chunks, used for embedding and optionally reranking), with an offline cache
- Chunking value `supervised` with `chunker_model_path`, `chunker_pairs_dataset`, `chunker_overlap: none | soft`, `chunker_top_chunks_per_doc` (pre-trained artifact; training out of scope)
- `corpus_representation: raw_chunks | llm_compiled_wiki` with an ingest-time compilation stage and a linked-page traversal retriever

## Why not expressible today
All `chunking_strategies` values are fixed algorithms with global size/overlap parameters; there is no LLM step at ingestion, no fitted per-document chunker and no alternative corpus representation (`reference/nimbf-capabilities.md`, Chunking).

## Evidence
| paper | screened | score | key result (verbatim quote, section) |
|---|---|---|---|
| [[arxiv-2610.36557]] | 2026-10-28 | 8 | "Across two self-constructed and three public datasets, both variants outperform existing chunking methods in complete-evidence recall in nearly all evaluated settings, under the same overlap regime and a fixed hybrid retriever." (Abstract) |
| [[arxiv-2611.34366]] | 2026-11-26 | 7 | "ConTra-2B outperforms the prompted 9B baseline using Anthropic's method and the PPLX-4B contextual encoder, with a margin of up to 3.15 points over their best overall scores, while indexing short documents 7.74 times and 2.15 times as fast as those baselines, respectively." (Abstract) |
| [[2612.02851]] | 2026-12-04 | 7 | "Wiki navigation is more accurate on questions that link several course topics, 9.96 vs. 9.49 out of 10" (Abstract) |

## Effort & dependencies
Medium (~1 week each for contextual prefixes and the supervised chunker; the compiled-wiki representation is L). QESChunker is blocked on license / code release (C=1).

## Status log
- 2026-12-15 migrated from proposals/*/new-axis.md (3 papers)
