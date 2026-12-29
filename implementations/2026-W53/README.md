# RAG Radar impl check — 2026-W53

| id | title | RAG-NIMBF | Blueprint | proposed | reason |
|---|---|---|---|---|---|
| arxiv-2612.36692 | Title anchors in LLM-free entity graphs (9) | missing | missing | yes (NIMBF) | pre-registered +10.08 R@5; not for Blueprint (loss on untitled news) |
| hf-Linkup-Platform_linkup-racine-sparse | Racine-sparse SPLADE (9) | missing | missing | yes (NIMBF) | BEIR-15 57.0 vs SPLADE-v3 50.5 (self-reported); Blueprint after a benchmark |
| arxiv-2612.34997 | OVHead attribution reranker (9) | missing | missing | no | white-box reranker plus labelled head selection (L); 12.16 s/query on RTX 3090; official MIT code at github.com/yixuantt/OVHead |
| hf-Linkup-Platform_linkup-racine-late-xs | Racine late-xs (8) | missing | missing | covered by 2026-W44/2609.38473 | ColBERT reranker proposed there, not on main; Racine needs `MultiVectorEncoder` + `trust_remote_code` instead of that loader |
| hf-minishlab_blink-8M | blink-8M static embedder (9) | exists | missing | no | ships a `StaticEmbedding` module, loads via `embedding_models: huggingface:minishlab/blink-8M`; gains shown only against static models, so no case for replacing nomic-embed-text |

Refs: RAG-NIMBF main@628bf0f, Enterprise_RAG_Blueprint feat/mcp-integration@4c1ad22 (other branches searched too).

Commands for the no-proposal rows: `git grep -n -i -E 'late.?interaction|colbert|model2vec|static|attribution|output_attentions|llm_rerank' main -- '*.py' '*.yaml'` (NIMBF), `git show main:benchmark/reranker.py`, `git show main:benchmark/embedding.py`; Blueprint grep over all branches.
