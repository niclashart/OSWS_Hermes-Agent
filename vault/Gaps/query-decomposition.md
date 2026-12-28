---
gap: query-decomposition
title: "Query decomposition, planning and expansion beyond HyDE / multi-hop follow-ups"
axis: Query-Transformation
status: open
papers: 9
effort: M
first_seen: 2026-10-30
updated: 2026-12-28
tags: [rag-radar, gap, Query-Transformation]
---
# Gap: Query decomposition, planning and expansion beyond HyDE / multi-hop follow-ups

**Axis:** [[Query-Transformation]] · **Papers:** 9 · **Effort:** M · **Status:** open

## What RAG-NIMBF would need
- `query_transformation: none | hyde | decomposition` / `query_decomposition: none | incremental-selfcontained | relation-centric` (+ `decomposition_max_depth`, `decomposition_llm`, `decomposition_prune_reranker`), sub-question loop reusing the multi-hop merge path
- Benchmark-level sub-question / answer cache (`subq_cache_enabled`) with reuse-rate metric
- Trace-merged multi-hop strategy (hop planner, quote binder, trace scorer, aggregator) as a `retrieval_strategy` value
- Learned query planner slot (`query_planner: none | learned_blueprint`) serving a released checkpoint, with execution-utility caching
- Constraint-aligned query expansion from an ontology / KG source (`retrieval_query_expansion: constraint_aligned`, expansion budget)
- Metrics: citation faithfulness (quote-support check), per-clause constraint coverage
- Iterative entity-to-title/label matched expansion (`retrieval_multihop_expansion: label_match`, fixed depth or convergence; needs a label index)

## Why not expressible today
`reference/nimbf-capabilities.md`: Query-Transformation offers only `retrieval_use_hyde` and multi-hop follow-up queries; "other rewriting / decomposition = new axis".

## Evidence
| paper | screened | score | key result (verbatim quote, section) |
|---|---|---|---|
| [[2610.37826]] | 2026-10-30 | 7 | "With a QA cache shared across 1,000 MuSiQue questions, 23.1% of sub-questions are answered from the cache, which reduces LLM calls by 12.9% without lowering accuracy." (Abstract) |
| [[arxiv-2611.15538]] | 2026-11-13 | 7 | "significantly outperforms all the baselines on both in-domain and out-of-domain tests, even surpassing Gemini-Pro." (Abstract) |
| [[arxiv-2611.28519]] | 2026-11-24 | 8 | "With a 9B reader under the HippoRAG~2 protocol, SupportChain reaches 63.0 F1 on MuSiQue, above the best earlier result of 59.2, which used a 20B reader." (Abstract) |
| [[arxiv-2611.33497]] | 2026-11-26 | 7 | "At $k=6$, CA-RAG increases Precision@$k$ from $0.5268$ to $0.5692$, pooled Recall@$k$ from $0.5402$ to $0.5950$, and F1@$k$ from $0.5389$ to $0.5672$ over standard RAG." (Abstract / Sec. 5.1) |
| [[arxiv-2612.01200]] | 2026-12-03 | 7 | "EGBO achieves the strongest aggregate performance among the evaluated RAG pipelines and improves macro-average EM and F1 over the strictly matched Base-GRPO control under both reasoners." (Abstract) |
| [[2612.15038]] | 2026-12-10 | 8 | "Across HotpotQA, 2WikiMultihopQA, and MuSiQue, ROPE achieves 4.7% higher average accuracy than the strongest baseline under a common encoder and answer model." (Abstract) |
| [[arxiv-2612.23682]] | 2026-12-16 | 9 | "correctness falls 21.6 pp — but the metrics a production system watches barely move. Lexical groundedness does not change at all (-1.0 pp, p = 8.2×10⁻¹) (Abstract)" |
| [[hf-UKPLab_RDR-8B]] | 2026-12-19 | 9 | "multi-hop Recall@5 on MuSiQue: 80.14 for RDR-8B tree RDR(4, 3) vs 63.16 for Qwen3-Embedding-8B initialization (paper, Table 1)" |
| [[arxiv-2612.37322]] | 2026-12-24 | 8 | "The convergent variant reaches 72.60% EM and 78.50% F1 on 2WikiMultiHopQA" (Abstract) |

## Effort & dependencies
Medium (~1–1.5 weeks): decomposition extends the existing `retrieval_multihop` loop; the cross-question cache is new stateful infrastructure. Several papers have no released pipeline (implement from the method description); planner training is out of scope.

## Status log
- 2026-12-15 migrated from proposals/*/new-axis.md (6 papers)
- 2026-12-21 added [[arxiv-2612.23682]]
- 2026-12-21 added [[hf-UKPLab_RDR-8B]]
- 2026-12-28 +1: [[arxiv-2612.37322]]
