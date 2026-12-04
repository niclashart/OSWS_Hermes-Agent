# Ontology-RAG: Zero-LLM-Index Subject–Document Ontologies and Receiver-Typed VirtualSet Traversal

arXiv:2612.05414 · Score 8/10 · Axis: New-Techniques (graph / multi-hop retrieval)

## Core idea
Compiles raw document repositories into a normalized executable subject–document ontology with zero LLM calls (subject mentions with sentence-scoped incidences instead of OpenIE triples), then retrieves in two modes: Light Mode — one fixed declarative VirtualSet expression with hybrid nearest/fts seeds, 2–3-hop SubjectMention expansion, residual gating, MMR, and bge-reranker-v2-m3 provenance-conditioned rerank; Heavy Mode — up to 5 rounds of LLM-driven VirtualSet traversal with a confidence router between modes.

## Results (verbatim quotes)
> "Light Mode reaches 86.48% macro Recall@5 (+12.64 pp EM / +13.98 F1 in same-reader QA) and Heavy Mode reaches 94.81% Recall@5 (74.36 F1, 1,000 queries)" (Abstract/Results)
> "on 2,255 MultiHop-RAG news queries, Light Mode transfers zero-shot at 78.45% Hits@4" (Abstract)
> "sentence-scoped SubjectMention incidences raise complete gold-chain connectivity to 88.1%, 69.1%, and 88.9% on MuSiQue, 2WikiMultiHopQA, and HotpotQA" (Abstract)

## Rubric
A 2 · B 2 · C 1 · D 2 · E 1 — zero-LLM graph indexing + agentic traversal is the graph/multi-hop gap; four benchmarks with strong baselines; built on Entitir (license of the full stack unclear); runs with bge-reranker + small LLM; needs a new retrieval component/adapter.

## Relevance for RAG-NIMBF
Not expressible today (graph retrieval beyond multi-hop follow-up queries). A `graph_index` / ontology-adapter axis would be needed; interesting because it needs zero indexing-LLM cost, making it feasible to benchmark. Vault: [[New-Techniques]].

## Status log
- 2026-12-04 screened
