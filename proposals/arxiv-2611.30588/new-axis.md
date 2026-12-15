# New-axis proposal — arXiv:2611.30588

**Paper:** "SuSi-RAG: A Hybrid Graph RAG for Equipment Maintenance" (arXiv:2611.30588) — vault note [[arxiv-2611.30588]], screened 2026-11-25, score 7/10.

## What the paper shows
Hybrid Graph RAG matching query and maintenance record via subgraph similarity; in production on a Bosch line 8+ months with an operational feedback loop. Quote (Abstract): "SuSi-RAG improves top-1 retrieval accuracy from 61.5% to 96.2% and expert-rated answer quality from 44.9% to 84.1% against a vector-based baseline."

## Why not expressible in RAG-NIMBF today
Graph/knowledge-graph retrieval is explicitly listed as not expressible; subgraph-similarity matching needs a graph store and a graph-matching retriever, none of which exist. Domain evidence is industrial (maintenance records, expert-rated quality), no public code — the gap it confirms is the same one as [[arxiv-2611.27350]] and [[arxiv-2611.31771]]: a KG/graph retrieval axis.

## What RAG-NIMBF would need
- A graph retrieval adapter (graph store backend + subgraph-similarity retriever) as a new `rag_system_adapter` or retrieval-strategy value, analogous to the managed-system adapters.
- Expert-rating as an evaluation channel (LLM judge with a rubric would approximate it via RAGAS, but expert-in-the-loop scoring is a human-eval mode).

## Estimated effort
Large (~2–3 weeks), and lower priority than the other graph-RAG evidence — single domain, no public code. This note mainly confirms the graph-retrieval gap rather than defining it.
