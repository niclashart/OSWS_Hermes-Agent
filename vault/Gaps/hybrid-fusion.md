---
gap: hybrid-fusion
title: "Hybrid BM25 + dense fusion (RRF) in the internal adapter"
axis: Retrieval
status: open
papers: 6
effort: M
first_seen: 2026-11-19
updated: 2026-12-18
tags: [rag-radar, gap, Retrieval]
---
# Gap: Hybrid BM25 + dense fusion (RRF) in the internal adapter

**Axis:** [[Retrieval]] · **Papers:** 5 · **Effort:** M · **Status:** open

## What RAG-NIMBF would need
- `retrieval_strategy: hybrid` in the internal adapter: BM25 index alongside the vector store, fusion by RRF or `retrieval_hybrid_alpha` weighting (honour keyword/vector weights in `internal`, not only in managed adapters)
- Hybrid metadata + text scoring with an abstain threshold that suppresses retrieval when no candidate passes
- Hierarchical, structure-aware retrieval: `retrieval_hierarchy: none | structure`, `retrieval_stage1_top_k` (section/chapter selection), `retrieval_token_budget` (span expansion), markdown-structure-aware index
- Evidence-expansion round: LLM judges sufficiency and formulates lexical follow-up cues (`retrieval_use_evidence_expansion`)
- Optional unified dense–sparse graph index as a `vector_db_backend` value with dynamic updates

## Why not expressible today
`reference/nimbf-capabilities.md`: hybrid keyword + vector weighting is "only honoured by managed adapters (`ragflow`, `optimaiserag`), not by `internal`", and hybrid BM25 + dense fusion (RRF) in the internal adapter is on the not-expressible list.

## Evidence
| paper | screened | score | key result (verbatim quote, section) |
|---|---|---|---|
| [[arxiv-2611.20758]] | 2026-11-19 | 7 | "In the mixed-weight setting, UniGraph delivers 27.6%~52.3% higher QPS than the fastest baseline on each dataset at Recall@100 >= 0.95." (Abstract) |
| [[arxiv-2611.25247]] | 2026-11-22 | 7 | — |
| [[arxiv-2611.29966]] | 2026-11-24 | 8 | "On QuALITY, hierarchical retrieval significantly beats flat top-$k$ (81.0% vs 70.4%, $p{=}0.0019$) and is statistically indistinguishable from feeding the full article ($p{=}0.74$)." (Abstract) |
| [[arxiv-2611.33124]] | 2026-11-25 | 7 | "On LongMemEval, it exceeds the strongest compared baseline by 7.20 points." (Abstract) |
| [[2612.08363]] | 2026-12-10 | 7 | "These similarities can be compared against a chosen threshold, which determines whether the system retrieves the most similar available item or abstains from retrieval, which avoids passing insufficiently relevant information to the agent." (Abstract) |
| [[arxiv-2612.27849]] | 2026-12-18 | 9 | "AgreRank improves over Dense+CE by 3.4-5.7% and over RRF+CE by 3.7-5.6% with the same retrieval and reranking models … These gains require no additional parameters or training." (Abstract) — needs sparse+dense consensus scoring AND query expansion, beyond a plain RRF fusion value |

## Effort & dependencies
Medium (~1 week for BM25 index + RRF fusion in the internal retriever; per-paper estimates range from S for the fusion value alone to L with hierarchy and a new backend). Cheapest concrete win per the 2026-11 gap report; hierarchy, evidence expansion and the UniGraph backend are follow-ups.

## Status log
- 2026-12-15 migrated from proposals/*/new-axis.md (5 papers)
- 2026-12-18 +1 paper: arxiv-2612.27849 (AgreRank, score 9)
