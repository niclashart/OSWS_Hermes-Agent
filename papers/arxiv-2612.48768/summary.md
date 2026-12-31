# Simeron Recall pairs dual-plane retrieval with encrypted and one-bit memory

arXiv: https://arxiv.org/abs/2612.48768 · Score 9/10 · Axis: Retrieval

## Core idea
Training-free memory for frozen LLMs: retrieval routes over rotated spherical (RaBitQ) codes plus keyed lexical Bloom filters, the generator model reranks its own candidates, and payloads sit in an encrypted compressed vault (default) or a 1-bit weight bank. For RAG-NIMBF the interesting parts are the retrieval backend and generator self-reranking.

## Key results (verbatim)
> "On every embedder, Simeron 4-bit RaBitQ surpasses pure BM25 on all six datasets and outperforms weighted SQLite strongly on pooled permutation tests, e.g., reaching 55.13 over 51.80 macro NDCG@10 on Qwen3-Embedding-0.6B" (Sec. "Modern open embedders, six-dataset official BEIR and de-confounded SQLite controls")

> "Bucketed listwise reranking runs 2.7-fold faster than bge-reranker-v2-m3 and 3.9-fold faster than Qwen3-Reranker-0.6B." (same section; compiled H100)

> "a generic support prompt hurts counter-argument retrieval on ArguAna and pointwise QA dips slightly on Qwen2.5-7B." (Sec. "Discussion", limitations)

## Rubric
- A=2: new retrieval/storage design plus self-reranking.
- B=2: SQuAD, Wikipedia, six BEIR sets; baselines BM25, FP32 dense, SQLite FTS5, external rerankers.
- C=2: code at https://github.com/simeronAI/simeron-recall, stated Apache-2.0.
- D=2: evaluated on Qwen3.5-4B; library states Ollama client support.
- E=1: needs a new retrieval/store adapter and a generator-as-reranker provider.

Caveat: vendor authors (Simeron Technologies), results self-reported; latency figures are from H100/A100.
