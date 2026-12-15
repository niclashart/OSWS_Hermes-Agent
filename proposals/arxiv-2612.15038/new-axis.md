# New axis proposal — ROPE: Relational Orchestration of Parallel Evidence (arxiv-2612.15038)

- Paper: https://arxiv.org/abs/2612.15038
- Verdict: **not expressible** in RAG-NIMBF today.

## What RAG-NIMBF would need
Relation-centric multi-hop retrieval: question compiled into dependency-aware
relation queries, parallel sentence retrieval, controlled assembly of evidence
groups ("4.7% higher average accuracy than the strongest baseline", Abstract).
Needs: a query-decomposition strategy beyond HyDE/multi-hop follow-ups
(`query_decomposition: relation`) and an evidence-grouping component between
retrieval and generation. Effort: L.
