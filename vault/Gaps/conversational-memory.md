---
gap: conversational-memory
title: "Conversational / agent memory lifecycle and multi-turn retrieval"
axis: New-Techniques
status: open
papers: 9
effort: L
first_seen: 2026-11-07
updated: 2026-12-21
tags: [rag-radar, gap, New-Techniques]
---
# Gap: Conversational / agent memory lifecycle and multi-turn retrieval

**Axis:** [[New-Techniques]] · **Papers:** 9 · **Effort:** L · **Status:** open

## What RAG-NIMBF would need
- Memory-construction stage between dataset and retriever: `memory_construction` / `conversational_memory: none | transcript-rag | compaction | semantic_boundaries | agentic` with `memory_tier_count`, `memory_decay`, `memory_reinforcement`
- Stateful index with merge / decay / priority operations and post-answer retrieval feedback (`memory_lifecycle`, `retrieval_feedback: none | attribution`, `feedback_rounds`)
- Evolving (stateful) embedding provider with an `index_update` lifecycle (`embedding_memory: none | evolving`)
- Retrieval units for dialogue: contiguous-span selector, multi-granularity units under a token budget; dynamic evidence memory across turns (`conversation_turns`)
- Multi-turn / paired evaluation mode (same questions to both arms, McNemar) and conversational-memory dataset adapters (LongMemEval, LoCoMo)

## Why not expressible today
RAG-NIMBF benchmarks are single-turn and stateless: the index is built once and queried independently, embedders are stateless, and no axis transforms dialogue history into a memory store.

## Evidence
| paper | screened | score | key result (verbatim quote, section) |
|---|---|---|---|
| [[arxiv-2611.07631]] | 2026-11-07 | 8 | "the full retrieval stack improves evidence recall@5 by 11.92 percentage points over bare cosine, with confidence-gated feedback adding 1.50 points overall without reference answers or reranker training." (Abstract) |
| [[arxiv-2611.09807]] | 2026-11-09 | 8 | "compaction scores 71.4 per cent against 64.6, a lead of 6.8 points (p = 5.5e-08) at 34 per cent fewer prompt tokens" (Abstract) |
| [[arxiv-2611.22425]] | 2026-11-19 | 7 | "On 22,398 official validation questions from HotpotQA, 2WikiMultihopQA, and MuSiQue, a frozen 2B answer model reaches 61.47, 43.26, and 30.58 F1 under a 400-token budget." (Abstract) |
| [[arxiv-2612.01976]] | 2026-12-03 | 7 | "Across four conversational memory benchmarks and four backbone LLMs, D-ACR achieves the highest retrieval hit and recall while retrieving fewer turns than other strong methods." (Abstract) |
| [[2612.05129]] | 2026-12-04 | 8 | "Mem-∞-1B reaches 72.6% LongMemEval-S accuracy versus Qwen3-Embedding-4B's 70.0%, while reducing peak GPU memory from 32.3 to 6.0 GB." (Sec. 4.2) |
| [[2612.05645]] | 2026-12-04 | 7 | "E2Mem achieves a 2.7× context compression ratio, substantially reducing memory cost while still outperforming strong baselines in accuracy (i.e., 4.1%∼47.0% gains)." (Abstract) |
| [[2612.14996]] | 2026-12-10 | 8 | "dynamic evidence memory compresses retrieval history without compromising reasoning, while dynamic retrieval improves evidence acquisition." (Abstract) |
| [[arxiv-2612.04967]] | 2026-12-19 | 7 | "On the Stockholm cohort, a Vendi count over sentence embeddings finds 7.6 distinct questions per 40 exported free draws, against 12.2 to 14.8 for constrained questions. (Abstract)" |
| [[arxiv-2612.20088]] | 2026-12-15 | 7 | "the reader answers 70.66% correctly with ImpliRead, against 44.34% with the strongest off-the-shelf model and 68.39% with Qwen3-Reranker-8B fine-tuned on ImpliMem, at 0.36x that reranker's latency and 0.10x its FLOPs (Abstract)" |

## Effort & dependencies
Large (~2–3 weeks): stateful multi-turn evaluation and an index-mutation API are new infrastructure; individual components (span selector, compaction prompt) are small. The LongMemEval adapter is shared with [[context-compression-selection]] (Vernier). RL-trained policies are out of scope; benchmark released behaviour only.

## Status log
- 2026-12-15 migrated from proposals/*/new-axis.md (7 papers)
- 2026-12-21 added [[arxiv-2612.04967]]
- 2026-12-21 added [[arxiv-2612.20088]]
