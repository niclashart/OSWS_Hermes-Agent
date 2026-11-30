# New-axis proposal — arXiv:2611.29966

**Paper:** "Structure-Exploiting Hierarchical Retrieval for Long Narrative Documents: A Precision-Oriented Alternative to Learned Abstraction Trees" (arXiv:2611.29966) — vault note [[arxiv-2611.29966]], screened 2026-11-24, score 8/10.

## What the paper shows
Two-level retriever over native document structure: chapter selection via hybrid BM25+dense over chapter recaps, then chapter-filtered dense search with section-aware span expansion under a token budget; content-hash delta ingestion reuses 94–99.7% of embeddings. Quote (Abstract): "On QuALITY, hierarchical retrieval significantly beats flat top-$k$ (81.0% vs 70.4%, $p{=}0.0019$) and is statistically indistinguishable from feeding the full article ($p{=}0.74$)."

## Why not expressible in RAG-NIMBF today
Two separate gaps (both in the "Not expressible" list): (1) hybrid BM25 + dense fusion (RRF) does not exist in the internal adapter — `retrieval_strategy` supports only `similarity`/`mmr`; (2) hierarchical/structural retrieval (select a document part first, then search within it, with a token-budgeted span expansion) is a two-stage policy the single-stage retriever cannot express.

## What RAG-NIMBF would need
- `retrieval_strategy: hybrid` with `retrieval_hybrid_alpha` or RRF parameter (dense + BM25 over the same corpus).
- A hierarchical retrieval component: config keys `retrieval_hierarchy: none | structure`, `retrieval_stage1_top_k` (chapter selection), `retrieval_token_budget` (span expansion), plus a markdown-structure-aware indexer (builds on `corpus_parser` markdown output).

## Estimated effort
Large (~2 weeks): BM25 index alongside the vector store plus fusion is a real retrieval-component addition; the structural two-stage layer depends on it.
