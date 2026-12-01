# 2611.35414 — SHREK: Scoring Hop-chains for Retrieval of Evidence over Knowledge Graphs

**Link:** https://arxiv.org/abs/2611.35414 · 2026-11-26 · PDF in `papers/2611.35414/paper.pdf`

## Core idea
Training-free KG retriever: traverses a locally bounded, relation-labeled OpenIE graph from question-named seed entities and scores whole passage chains jointly with a pretrained cross-encoder — no LLM call inside the retrieval loop, no dense fallback, no corpus-wide PPR walk (unlike HippoRAG 2).

## Key results (verbatim)
> "SHREK performs within 1.1 Token F1 points of HippoRAG 2 on average, surpasses it on PopQA by 6.6 points and HotpotQA by 1.9 points, and scores above our dense retrieval baseline on all four multi-hop datasets." (Abstract)
> "SHREK achieves this without any LLM call inside the retrieval loop, without a dense fallback, and without corpus-wide graph traversal." (Abstract)
> "passage-chain scoring deteriorates beyond two hops, and missing seed entities can produce empty retrievals." (Abstract, limitations)

## Rubric (8/10)
- A 2 — graph RAG (hop-chain retrieval), a documented NIMBF gap.
- B 2 — 7 datasets from the HippoRAG 2 suite, 8 systems, per-question comparison, ablations + failure study.
- C 2 — open models only (cross-encoder + OpenIE); training-free.
- D 2 — consumer-GPU scale (cross-encoder scoring).
- E 0 — graph retrieval needs a framework redesign (new index type, retriever, adapters).

## Affected axis
New-Techniques (Graph-RAG: relation-labeled hop-chain retrieval).

## Source data (retrieved 2026-12-01)
Abstract + arxiv.org/html/2611.35414.
