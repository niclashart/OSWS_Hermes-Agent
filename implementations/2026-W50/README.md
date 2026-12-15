# Implementation check 2026-W50

| id | title | NIMBF | Blueprint | proposed | reason |
|---|---|---|---|---|---|
| 2611.40954 | Vernier: single-pass joint evidence selection under token budget | missing | not-applicable | yes (NIMBF) | No selection stage between rerank and prompt; beats full-budget reranking +2.5-2.8 pp at −50-57% tokens; 1.7B open weights |
| arxiv-2611.41367 | Conflict-Aware RAG: conflict detection, reranking, adaptive context selection | partial | missing | yes (Blueprint) | Ingestion-time conflict admission absent (chunks added unconditionally, `vector_store.py:53`); contamination 85%→18% |
| arxiv-2612.02208 | GovernRAG: knowledge-scope + grounding contracts | missing | partial | no | Evidence weak-ish: live pilot n=10 queries, own heuristic verifier abstains on half the answerable queries (task success 50%) — not strong enough for a full proposal; governance axis tracked in fit check |
| 2612.05509 | PharmkGPT: KG-enhanced RAG for biomedical QA | missing | not-applicable | no | Graph-RAG gap already tracked as new axis; domain KG from 284k PubMed abstracts is a domain-specific index, not a benchmark axis value; no code/license stated |
| 2612.05414 | Ontology-RAG: zero-LLM ontology index + VirtualSet traversal | missing | not-applicable | no | Zero-LLM graph indexing is promising for the graph axis, but full stack built on Entitir with unclear license + own VirtualSet DSL — a port would be a project, not a proposal; tracked in fit check |
