---
gap: misc-unclustered
title: "Unclustered single-paper gaps (corpus consistency task, stratified / domain dataset adapters)"
axis: New-Techniques
status: open
papers: 6
effort: M
first_seen: 2026-12-01
updated: 2026-12-21
tags: [rag-radar, gap, New-Techniques]
---
# Gap: Unclustered single-paper gaps (corpus consistency task, stratified / domain dataset adapters)

**Axis:** [[New-Techniques]] · **Papers:** 6 · **Effort:** M · **Status:** open

## What RAG-NIMBF would need
- New benchmark stage `consistency` (pair candidate mining, contradiction-aware reranking, document-context verification; metric `contradiction_f1`)
- Spread-stratified dataset adapter (angular radius of gold passages computed at load time) with recall per spread bucket
- OT-device benchmark dataset adapter (device-manual corpus) for the existing `retrieval_mode: direct` vs. `retrieval` control

## Why not expressible today
Each paper needs a capability no other migrated paper shares: a non-QA corpus task, or a dataset adapter / stratification that `hf-generic` alone does not provide.

## Evidence
| paper | screened | score | key result (verbatim quote, section) |
|---|---|---|---|
| [[2611.36774]] | 2026-12-01 | 7 | "CLASH achieves F1 scores between .840 and .921, while natural language inference (NLI) and whole-document prompting reach at most .340 in matched comparisons." (Abstract) |
| [[2612.14861]] | 2026-12-10 | 8 | "a Wikipedia-based stress test with 31,089 audited queries and broad spread variation within each evidence count" (Abstract) |
| [[2612.15217]] | 2026-12-10 | 8 | "The oracle-RAG condition improves accuracy, reaching 86-97% for every model overall. This shows that even small open-weight models can be competitive with frontier models when given the correct context." (Abstract) |
| [[arxiv-2612.19826]] | 2026-12-15 | 8 | "Evaluating 18 competitive retrievers and 10 rerankers reveals a severe performance ceiling, where the top retriever, ColBERTv2, achieves a Precision@R of only 0.245 (Abstract)" |
| [[arxiv-2612.23599]] | 2026-12-19 | 8 | "Dense exceeds BM25 by 16.34 percentage points (pp) in Recall@10. Hybrid gains 1.73 pp with native links and loses 10.74 pp with reranking. (Sec. 4.2)" |
| [[arxiv-2612.25729]] | 2026-12-17 | 7 | "Qwen led Bilge by 10.4 points (95% instrument-clustered interval 8.6 to 12.2), reversing their order on a developer-reported general benchmark (Abstract)" |

## Effort & dependencies
Medium for the consistency stage (~1 week); the two dataset adapters are S. Re-cluster when further papers arrive.

## Status log
- 2026-12-15 migrated from proposals/*/new-axis.md (3 papers)
- 2026-12-21 added [[arxiv-2612.19826]]
- 2026-12-21 added [[arxiv-2612.23599]]
- 2026-12-21 added [[arxiv-2612.25729]]
