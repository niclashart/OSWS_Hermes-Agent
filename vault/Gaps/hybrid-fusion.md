---
gap: hybrid-fusion
title: "Hybrid retrieval beyond BM25 + dense RRF: metadata scoring, hierarchy, evidence expansion"
axis: Retrieval
status: open
papers: 7
effort: M
first_seen: 2026-11-19
updated: 2026-12-21
tags: [rag-radar, gap, Retrieval]
---
# Gap: Hybrid retrieval beyond BM25 + dense RRF: metadata scoring, hierarchy, evidence expansion

**Axis:** [[Retrieval]] · **Papers:** 7 · **Effort:** M · **Status:** open

## What RAG-NIMBF would need
- ~~`retrieval_strategy: hybrid` in the internal adapter: BM25 index alongside the vector store, fusion by RRF or `retrieval_hybrid_alpha` weighting~~ — shipped: `retrieval_strategy: hybrid` (BM25 + dense, weighted RRF k=60, `retrieval_hybrid_alpha`) is expressible in `internal`
- Hybrid metadata + text scoring with an abstain threshold that suppresses retrieval when no candidate passes
- Hierarchical, structure-aware retrieval: `retrieval_hierarchy: none | structure`, `retrieval_stage1_top_k` (section/chapter selection), `retrieval_token_budget` (span expansion), markdown-structure-aware index
- Evidence-expansion round: LLM judges sufficiency and formulates lexical follow-up cues (`retrieval_use_evidence_expansion`)
- Optional unified dense–sparse graph index as a `vector_db_backend` value with dynamic updates

## Why not expressible today
Plain BM25 + dense RRF fusion is now expressible (`retrieval_strategy: hybrid`, see `reference/nimbf-capabilities.md`); papers that only need that fusion value get a proposal, not a gap entry.
Still missing: metadata + text scoring with an abstain threshold, hierarchical retrieval, the evidence-expansion round, consensus scoring with query expansion (AgreRank) and a unified dense–sparse graph backend.

## Evidence
| paper | screened | score | key result (verbatim quote, section) |
|---|---|---|---|
| [[arxiv-2611.20758]] | 2026-11-19 | 7 | "In the mixed-weight setting, UniGraph delivers 27.6%~52.3% higher QPS than the fastest baseline on each dataset at Recall@100 >= 0.95." (Abstract) |
| [[arxiv-2611.25247]] | 2026-11-22 | 7 | — |
| [[arxiv-2611.29966]] | 2026-11-24 | 8 | "On QuALITY, hierarchical retrieval significantly beats flat top-$k$ (81.0% vs 70.4%, $p{=}0.0019$) and is statistically indistinguishable from feeding the full article ($p{=}0.74$)." (Abstract) |
| [[arxiv-2611.33124]] | 2026-11-25 | 7 | "On LongMemEval, it exceeds the strongest compared baseline by 7.20 points." (Abstract) |
| [[2612.08363]] | 2026-12-10 | 7 | "These similarities can be compared against a chosen threshold, which determines whether the system retrieves the most similar available item or abstains from retrieval, which avoids passing insufficiently relevant information to the agent." (Abstract) |
| [[arxiv-2612.27849]] | 2026-12-18 | 9 | "AgreRank improves over Dense+CE by 3.4-5.7% and over RRF+CE by 3.7-5.6% with the same retrieval and reranking models … These gains require no additional parameters or training." (Abstract) — needs sparse+dense consensus scoring AND query expansion, beyond a plain RRF fusion value |
| [[arxiv-2612.27849]] | 2026-12-18 | 9 | "AgreRank improves over Dense+CE by 3.4-5.7% and over RRF+CE by 3.7-5.6% … achieving nDCG@10 of 0.706 and 0.627 with a lightweight 33M-parameter cross-encoder. (Abstract)" |

## Effort & dependencies
Medium (~1 week for BM25 index + RRF fusion in the internal retriever; per-paper estimates range from S for the fusion value alone to L with hierarchy and a new backend). Cheapest concrete win per the 2026-11 gap report; hierarchy, evidence expansion and the UniGraph backend are follow-ups.

## Status log
- 2026-12-15 migrated from proposals/*/new-axis.md (5 papers)
- 2026-12-20 core fusion shipped in RAG-NIMBF (`retrieval_strategy: hybrid`); capability reference regenerated from code; gap stays open for the follow-ups
- 2026-12-18 +1 paper: arxiv-2612.27849 (AgreRank, score 9)
- 2026-12-21 added [[arxiv-2612.27849]]
