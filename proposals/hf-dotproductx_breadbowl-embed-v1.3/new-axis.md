# New-axis proposal — hf-dotproductx/breadbowl-embed-v1.3

**Model:** dotproductx/breadbowl-embed-v1.3 — vault note [[hf-dotproductx_breadbowl-embed-v1.3]], screened 2026-11-27, score 8/10.

## What the model shows
Late-interaction slot model (Qwen3.5-0.8B backbone, 755M params, Apache-2.0): passages encoded once into 16 routing/value slot pairs; routing vectors retrieve candidates, value vectors rerank by attention over stored values — no second model pass at query time. Quotes (model card): "Level with Qwen3-Embedding-0.6B + Qwen3-Reranker-0.6B on MS MARCO and DL19, and 5.5 nDCG@10 ahead on DL20." "50× faster rerank. 2.9 ms against 150 ms on the same candidates." BEIR 55.1 mean over 15 tasks (self-reported).

## Why not expressible in RAG-NIMBF today
Not slot-ready on either axis: (1) not a sentence-transformers embedder — needs a custom index over routing/value vectors, so `embedding_models: huggingface:` cannot load it; (2) it fuses embedding + reranking into one model, while RAG-NIMBF's axes assume separate components. Late-interaction models are explicitly listed as needing a new provider.

## What RAG-NIMBF would need
- A new provider family `slotlate:` (or a generic `late_interaction:` backend): builds its own index format, exposes both retrieval and reranking, and a config flag to disable the separate reranker when it is active.

## Estimated effort
Medium-large (~1.5 weeks): custom index + provider; CUDA path of the model is unvalidated upstream — verify latency claims before investing.
