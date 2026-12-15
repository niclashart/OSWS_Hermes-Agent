# Lease: Certified Reuse of Sparse Attention Routes for Long-Context Decoding

**arXiv:** https://arxiv.org/abs/2612.21489 · 2026-12-14 · IIT Hyderabad et al.

## Core idea
Chunk-level sparse-attention routers rescore every KV chunk at every decoding step. Lease reuses a route across steps but only while a certificate proves it is still the router's exact top-k: because prefix keys are frozen, each chunk's score change is bounded by query drift times its key norm, and an envelope of these bounds reduces the proof to one comparison per step. Failed certificates trigger norm/low-rank screens and exact repair via partial rescoring; the same bounds order KV prefetching from host memory.

## Results
> "On Llama-3.1-8B at 128K tokens, Lease reproduces the full router's route in every layer, head, and step, and hence its RULER, NIAH, and LongBench scores, while scoring 4.5% of the chunks; routing becomes 9.1× faster and decoding 1.28× faster, against 76.8–94.1% exact routes for heuristic reuse." (Abstract)
> "With the KV cache offloaded, Lease decodes 1.80× faster than per-step routing." (Abstract)

## Rubric
A 1 · B 2 · C 0 · D 1 · E 0 — decoding-time attention routing, not a RAG pipeline stage; strong experiments (Llama-3.1-8B, 128K, three benchmarks) but no code released.

## Relevance for RAG-NIMBF
None directly — inference-time efficiency technique inside the LLM, no retriever/chunker/reranker/prompt axis affected. Logged for long-context efficiency awareness.

## Status log
- 2026-12-15 screened (score 4, logged)
