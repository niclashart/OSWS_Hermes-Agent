# EmbeddingNandi-450M (HF model card)

- **Type:** HF embedding model (`FrontiersMind/EmbeddingNandi-450M`), 445M params, Apache-2.0
- **Screened:** 2026-11-29 · **Score:** 8/10 (A2 B2 C2 D2 E2)
- **Axis:** Embedding · **Slot:** `embedding_models: huggingface:FrontiersMind/EmbeddingNandi-450M`
- Card: https://huggingface.co/FrontiersMind/EmbeddingNandi-450M (no technical report yet, marked TODO)

## Core idea
Open long-context multilingual embedder (English + 13 Indic languages native script + romanized/Hinglish, Arabic, Indonesian, Malay) built on NandiBERT-450M. 32,768-token context, 1024-dim Matryoshka vectors (truncatable to 768/512/256/128), grouped-query attention, mean pooling + cosine. Loadable via SentenceTransformer with `trust_remote_code=True`; `encode_query`/`encode_document` add task prompts (EmbeddingGemma-style format).

## Key results (model card, MTEB re-evaluation with mteb 2.26.19, official loader settings)
> "Mean task scores on MTEB(eng, v2) (41 tasks), MTEB(Code, v1) (12 tasks) and MTEB(Indic, v1) (20 tasks). We re-evaluated every model in this table ourselves with the same code, the open-source MTEB library"

- Average over the three suites: **74.22** vs Qwen3-Embedding-0.6B 69.69, EmbeddingGemma 2 71.40.
- MTEB(Indic, v1) retrieval: **90.89** vs Qwen3 78.25, e5-large-instruct 84.51.
- MTEB(Code, v1): **78.42** (best).
- MTEB(eng, v2): 67.61 — **below** Qwen3-Embedding-0.6B (70.09); English retrieval 52.29 vs Qwen3 59.55.

## Rubric
A 2 — new clear option for the Embedding axis: 32K context + Indic/Arabic multilingual at 445M, beats Qwen3 on Indic/Code MTEB. B 2 — MTEB with named baselines, same eval library, though self-reported. C 2 — Apache-2.0 weights, sentence-transformers loadable. D 2 — 445M, well within consumer GPU. E 2 — SentenceTransformer-loadable (`trust_remote_code=True`); RAG-NIMBF slot `huggingface:` directly usable.

## Caveats
English MTEB weaker than Qwen3-Embedding-0.6B — main value is long-context multilingual (esp. Indic) retrieval, not English-only benchmarks. Requires `trust_remote_code=True` (custom architecture `NandiEncoderModel`) — check RAG-NIMBF embedder provider supports this. No technical report (TODO) → training details unverifiable.

## Fit
Mode 2 expressible iff E=2 (yes): one-axis experiment comparing `huggingface:FrontiersMind/EmbeddingNandi-450M` against the current default embedder. Note: RAG-NIMBF chunking typically <32K tokens, so the long-context advantage only materializes with large chunk sizes or corpus-level chunks.
