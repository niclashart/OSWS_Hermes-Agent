# New-axis proposal — arXiv:2612.05129

**Paper:** "Mem-inf: Test-time Evolving Memory Embedding Models" — vault note [[2612.05129]], screened 2026-12-03, score 8/10.

## What the paper shows
Mem-∞ (1B/4B) embedding models whose parameters evolve with incoming experience: a learned writer accumulates contexts into an associative state modulating attention projections; each query evokes a just-in-time memory embedding. Quote (Sec. 4.2): "Mem-∞-1B reaches 72.6% LongMemEval-S accuracy versus Qwen3-Embedding-4B's 70.0%, while reducing peak GPU memory from 32.3 to 6.0 GB."

## Why not expressible in RAG-NIMBF today
Embedders are stateless in RAG-NIMBF (`embedding_models`); a model whose state updates during ingestion breaks the index-then-query assumption and the sentence-transformers interface.

## What RAG-NIMBF would need
- Embedding provider with an explicit `index_update` lifecycle (writer pass at ingestion); config key `embedding_memory: <none | evolving>`; conversational-memory dataset adapter.

## Estimated effort
Medium–Large: provider lifecycle changes; only worthwhile if the checkpoints are released under an open license.
