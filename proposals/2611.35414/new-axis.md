# New-axis proposal — arXiv:2611.35414

**Paper:** "SHREK: Scoring Hop-chains for Retrieval of Evidence over Knowledge Graphs" — vault note [[2611.35414]], screened 2026-11-30, score 7/10.

## What the paper shows
Training-free KG retriever: traverses a locally bounded, relation-labeled OpenIE graph from question-named seed entities and scores whole passage chains jointly with a pretrained cross-encoder — no LLM call in the retrieval loop. Quote (Abstract): "SHREK performs within 1.1 Token F1 points of HippoRAG 2 on average, surpasses it on PopQA by 6.6 points and HotpotQA by 1.9 points, and scores above our dense retrieval baseline on all four multi-hop datasets."

## Why not expressible in RAG-NIMBF today
Graph RAG / knowledge-graph retrieval is listed as not expressible (reference/nimbf-capabilities.md). SHREK's chain-level cross-encoder scoring over OpenIE hop-chains needs a graph index, a seed-entity extractor, and a chain scorer — none of these are config values.

## What RAG-NIMBF would need
- A `retrieval_strategy: graph_chain` variant in the internal adapter: build/store an OpenIE graph at index time, extract seed entities at query time, score chains with the existing cross-encoder reranker.
- Config keys: `graph_chain_max_hops`, `graph_chain_beam` (locality bound), reuse `reranker_models` for chain scoring.

## Estimated effort
Large (~2–3 weeks): new indexer + retriever component, plus graph persistence; the cross-encoder interface can be reused.
