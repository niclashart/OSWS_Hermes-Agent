# New-axis proposal — arXiv:2611.32917

**Paper:** "SOARS: System One Assisted Reranking for Agentic Search" (arXiv:2611.32917) — vault note [[arxiv-2611.32917]], screened 2026-11-25, score 7/10.

## What the paper shows
Training-free LLM ("System One") reranking at each step of an agentic deep search: a single calibrated relevance call over question + sub-query reduces search calls and cost. Quote (Abstract): "improves GPT-5.4 Mini's accuracy from 73.9% to 84.7% while reducing search calls from 23 to 14."

## Why not expressible in RAG-NIMBF today
Two gaps: (1) `reranker_models` accepts only sentence-transformers CrossEncoders — LLM-based reranking needs a new provider; (2) reranking happens inside the iterative retrieval loop (`retrieval_multihop` rounds), while the current reranker runs once after retrieval.

## What RAG-NIMBF would need
- New reranker provider `llm-reranker` (`reranker_models: llm:<model>`): prompt-based relevance scoring reusing the existing `Reranker` protocol.
- Config key `reranker_scope: post_retrieval | per_round` so per-round reranking plugs into the multi-hop loop.

## Estimated effort
Small-medium (~3–4 days): one provider class + a scope flag in the multi-hop loop. Uses existing provider plumbing (`ollama:`/`openai:`).
