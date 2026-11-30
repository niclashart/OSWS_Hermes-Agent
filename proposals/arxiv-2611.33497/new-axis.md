# New-axis proposal — arXiv:2611.33497

**Paper:** "CA-RAG: Constraint-Aligned Retrieval for Structurally Faithful Long-Form Generation" (arXiv:2611.33497) — vault note [[arxiv-2611.33497]], screened 2026-11-26, score 7/10.

## What the paper shows
Retrieval queries are conditioned on ontology-derived structural constraints and policy-grounded KG relations so retrieved evidence covers mandatory clauses in compliance-sensitive long-form generation. Quote (Abstract / Sec. 5.1): "At $k=6$, CA-RAG increases Precision@$k$ from $0.5268$ to $0.5692$, pooled Recall@$k$ from $0.5402$ to $0.5950$, and F1@$k$ from $0.5389$ to $0.5672$ over standard RAG."

## Why not expressible in RAG-NIMBF today
Query rewriting beyond HyDE and multi-hop follow-ups is explicitly not expressible. CA-RAG needs a structured constraint source (ontology/KG) that rewrites or augments the query before retrieval — a new query-transformation input type, not just another prompt template.

## What RAG-NIMBF would need
- New query-transformation value `retrieval_query_expansion: constraint_aligned` with config keys for the constraint source (ontology path / KG endpoint) and expansion budget.
- Retrieval metrics (P/R/F1@k) already exist via custom metrics; constraint-coverage metrics per clause would be a further custom metric.

## Estimated effort
Medium (~1 week): query-expansion hook + constraint-source loader; CC BY data available, no public code.
