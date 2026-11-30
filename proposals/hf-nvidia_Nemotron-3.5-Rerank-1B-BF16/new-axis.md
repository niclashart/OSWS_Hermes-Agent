# New-axis proposal — nvidia/Nemotron-3.5-Rerank-1B-BF16

**Model:** nvidia/Nemotron-3.5-Rerank-1B-BF16 — vault note [[hf-nvidia_Nemotron-3.5-Rerank-1B-BF16]], screened 2026-11-28, score 8/10.

## What the model shows
1.6B multilingual (34 languages incl. German) + multimodal cross-encoder reranker from NVIDIA (OpenMDW-1.1 license). Quote (model card, Evaluation Dataset): "Benchmark Score: NDCG@10" — ViDoRe V3 63.50 (image) / 64.66 (text) / 64.79 (image+text), MIRACL-VISION 72.17; beats Qwen3-VL-Reranker-2B on all four (+2.6 to +6.9).

## Why partially expressible
**Text reranking is expressible today** → config proposal possible in a future week: `reranker_models: huggingface:nvidia/Nemotron-3.5-Rerank-1B-BF16` vs. the current default cross-encoder. Not proposed here because the model card's headline wins are on *multimodal* benchmarks (page images); a text-only squad experiment would mostly re-measure a known cross-encoder class. **Multimodal reranking (page image / text+image) is not expressible**: RAG-NIMBF's reranker slot passes text only, and its document-parsing stage has no image-passage pipeline to rerank.

## What RAG-NIMBF would need
- Multimodal reranking: parser/image-passage representation (e.g. page images from `corpus_parser`) + a reranker provider that accepts (query, image) pairs — new provider beyond `CrossEncoder`, plus a `reranker_input: text | image | text+image` key.
- Prerequisite: an OCR/parsing stage that retains page images (currently parsing metrics only).

## Estimated effort
Large: depends on an image-passing pipeline end-to-end (parsing → retrieval → reranking). Text-only config proposal can precede it at zero framework cost.
