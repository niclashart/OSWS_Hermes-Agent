---
gap: evidence-sufficiency-gate
title: "Evidence-sufficiency gates, stopping criteria and calibrated evidence sets"
axis: New-Techniques
status: open
papers: 4
effort: M
first_seen: 2026-11-11
updated: 2026-12-15
tags: [rag-radar, gap, New-Techniques]
---
# Gap: Evidence-sufficiency gates, stopping criteria and calibrated evidence sets

**Axis:** [[New-Techniques]] · **Papers:** 4 · **Effort:** M · **Status:** open

## What RAG-NIMBF would need
- Post-retrieval gate: LLM-judged sufficiency + grounding check with one repair round and abstention (`grounding_contract: <bool>`)
- Sufficiency-driven retrieval loop: `retrieval_sufficiency_loop: <bool>` (insufficiency triggers extra queries, budget-capped); stopping criterion and retrieval-budget allocation across collections for agentic retrieval
- Calibrated evidence sets: `evidence_set: none | conformal-2sided` with `conformal_alpha` (α sweep as a matrix axis), calibration-split handling
- Knowledge-scope contract: frozen snapshot hash checked at query time (`knowledge_scope_contract: <path>`)
- Metrics: support / refutation coverage and set size, out-of-scope leakage, abstention accuracy; structured-output mode (cell accuracy, fill rate)

## Why not expressible today
Self-reflective / corrective RAG loops beyond MCP agentic tool use are on the not-expressible list in `reference/nimbf-capabilities.md`; there is no stage that decides whether retrieved evidence suffices before generation, and no coverage-calibrated selection.

## Evidence
| paper | screened | score | key result (verbatim quote, section) |
|---|---|---|---|
| [[arxiv-2611.10335]] | 2026-11-11 | 7 | "CES closely tracks nominal coverage across α∈{0.05,0.10,0.15,0.20,0.30}, with maximum deviations of 3.0 percentage points for support and 5.4 for refutation." (Abstract) |
| [[arxiv-2611.26398]] | 2026-11-22 | 7 | "improves Mean Reciprocal Rank by 26.7% (relative)" (vault note) |
| [[arxiv-2612.02208]] | 2026-12-03 | 8 | "Each unrestricted configuration (dense and hybrid) returned 9 out-of-scope chunks among 50 retrieved results and crossed the approved boundary in 6 of 10 live queries. No out-of-scope chunks were observed for human-scoped retrieval or GovernRAG." (Evaluation) |
| [[arxiv-2612.03623]] | 2026-12-03 | 7 | "the adaptive RAG pipeline was the most accurate on every dataset ... It reached 89.9% cell accuracy against 85.1% and 70.4%, while issuing 41% fewer searches and incurring approximately 26% lower cost." (Abstract) |

## Effort & dependencies
Medium (~1 week): the judge infrastructure (`eval_critic_*`) exists; work is a gate stage, a capped retrieval loop and the coverage / leakage metrics. Conformal sets have no reference code (implement from the paper); agentic budget allocation across collections is L and could build on [[query-routing]].

## Status log
- 2026-12-15 migrated from proposals/*/new-axis.md (4 papers)
