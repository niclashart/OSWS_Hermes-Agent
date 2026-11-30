# New-axis proposal — arXiv:2611.30335

**Paper:** "MH-RAG-DIVE: Dynamic and Cost-Efficient Multi-Hop RAG Evaluation via Tree-Cached Dialogue Simulation" (arXiv:2611.30335) — vault note [[arxiv-2611.30335]], screened 2026-11-25, score 8/10.

## What the paper shows
Dynamic evaluation for multi-hop multi-turn RAG: a Context Discoverer generates multi-hop questions from combinable documents mid-conversation; a Conversation Cacher reuses simulated turns across runs. Quote (Abstract): "the Conversation Cacher substantially reduces token consumption, demonstrating its potential to make dynamic evaluation more cost-efficient."

## Why not expressible in RAG-NIMBF today
All dataset adapters are static: they load fixed questions up front (`dataset.name`, `sample_size`). There is no adapter type that generates questions dynamically via an LLM user simulator during the benchmark run, no multi-turn conversation loop, and no caching layer across runs.

## What RAG-NIMBF would need
- A new dataset-adapter type `dynamic-simulation` (alongside `squad`, `jsonl`, …): simulated-user LLM, question generator seed corpus, per-turn context accumulation.
- A conversation cache (`eval_simulation_cache_path`) that stores/reuses simulated turns keyed by (question-generator state, RAG answer) so ablation runs share identical user turns.
- Cost reporting already exists (`costing.py`, `llm_performance_*`) and can count judge/simulator tokens.

## Estimated effort
Medium (~1 week): new adapter class + cache file format; the orchestration loop can extend the existing evaluation driver. CC-BY code and data available for reference.
