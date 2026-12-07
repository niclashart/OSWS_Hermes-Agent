# New-axis proposal — arXiv:2612.05414

**Paper:** "Ontology-RAG: Zero-LLM-Index Subject-Document Ontologies and Receiver-Typed VirtualSet Traversal for Multi-Hop Reasoning" — vault note [[2612.05414]], screened 2026-12-04, score 8/10.

## What the paper shows
Compiles document repositories into a normalized subject–document ontology with zero LLM calls; retrieval via declarative VirtualSet expressions (Light Mode) or up to 5 rounds of LLM-driven traversal with a confidence router (Heavy Mode). Quote (Abstract): "Light Mode reaches 86.48% macro Recall@5 (+12.64 pp EM / +13.98 F1 in same-reader QA)" and "on 2,255 MultiHop-RAG news queries, Light Mode transfers zero-shot at 78.45% Hits@4."

## Why not expressible in RAG-NIMBF today
Graph/ontology retrieval is a listed gap; here the graph is subject–document incidence (no LLM at index time) with a typed set-expression query language — a distinct mechanism from SHREK's OpenIE chains.

## What RAG-NIMBF would need
- Indexer `ontology_subject_mentions` (no-LLM graph build); retriever `virtualset_traversal` with `ontology_mode: <light | heavy>`; reranker reuse (bge-reranker-v2-m3 provenance-conditioned).

## Estimated effort
Large (~2–3 weeks): new index + query language interpreter; reranker and dataset sides reusable.
