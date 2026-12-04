# Mem-∞: Test-time Evolving Memory Embedding Models

arXiv:2612.05129 · Score 8/10 · Axis: New-Techniques (memory embedding models)

## Core idea
Mem-∞ (1B/4B) is an embedding model family whose parameters evolve with incoming experience: a learned writer accumulates contexts into an associative state that modulates the generator's attention projections via low-rank coupling; each query evokes a just-in-time "hazy memory embedding" for retrieval. Memory formation and recall are learned end-to-end instead of delegated to external scaffolds.

## Results (verbatim quotes)
> "With naive RAG, Mem-∞-4B achieves 95.0% accuracy on LoCoMo; with simple multi-turn agentic RAG, it reaches 77.0% on BEAM-1M, exceeding Hindsight, Zep and Mem0." (Abstract)
> "Mem-∞-1B reaches 72.6% LongMemEval-S accuracy versus Qwen3-Embedding-4B's 70.0%, while reducing peak GPU memory from 32.3 to 6.0 GB" (Sec. 4.2, Table 6)
> "Updating S_t costs only 0.0762 and 0.0599 seconds ... accounting for 1.38% and 0.44% of context processing" (Sec. 4.2)

## Rubric
A 2 · B 2 · C 1 · D 2 · E 1 — test-time evolving embedders are a new technique beyond the static-embedder axis; strong multi-benchmark evidence with strong baselines; weights availability not confirmed; 1B/4B run in 6–17.9 GB VRAM; not a drop-in sentence-transformers embedder (needs state updates per ingest).

## Relevance for RAG-NIMBF
Not expressible today: `embedding_models` assumes a frozen sentence-transformers model. A provider with per-corpus state updates would be a new embedder provider type. Vault: [[New-Techniques]].

## Status log
- 2026-12-04 screened
