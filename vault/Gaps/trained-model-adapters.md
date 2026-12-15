---
gap: trained-model-adapters
title: "Fine-tuned / adapter-based generators and trained retrievers"
axis: Generator
status: open
papers: 3
effort: L
first_seen: 2026-11-04
updated: 2026-12-15
tags: [rag-radar, gap, Generator]
---
# Gap: Fine-tuned / adapter-based generators and trained retrievers

**Axis:** [[Generator]] · **Papers:** 3 · **Effort:** L · **Status:** open

## What RAG-NIMBF would need
- Generator provider with adapter weights (`huggingface:` causal-LM with LoRA path, or `ollama:` modelfile); `parametric_memory: none | <adapter id>`
- Offline (out-of-run) training helper documented separately; memory-size / storage metric
- Embedding-model registry entries for domain-pretrained checkpoints (only if released as sentence-transformers)
- Position-stratified answer metric (evidence first / middle / last) to measure lost-in-the-middle flattening

## Why not expressible today
"Fine-tuned or trained retrievers" are on the not-expressible list in `reference/nimbf-capabilities.md`; generators are plain `ollama:` / `openai:` model IDs with no adapter slot.

## Evidence
| paper | screened | score | key result (verbatim quote, section) |
|---|---|---|---|
| [[arxiv-2611.00450]] | 2026-11-04 | 8 | "ResMem reduces the storage retained for teacher construction by 94.7% compared with the evaluated kNN pipeline. Across five question answering datasets, ResMem raises mean token F1 from 32.83% for the frozen LLM to 34.48%." (Abstract) |
| [[arxiv-2611.19862]] | 2026-11-19 | 8 | "Compared with PubMedBERT, it improved mean average precision (MAP) by 37.0% and Recall@100 by 29.1%." (Abstract) |
| [[arxiv-2611.28638]] | 2026-11-24 | 8 | "On six models from 1.5B to 32B parameters, ExSD raises both average and worst-position accuracy against the frozen model, including on a held-out test split." (Abstract) |

## Effort & dependencies
Large overall (adapter training pipeline + provider plumbing); the LoRA-capable generator provider alone is ~2–3 days and the position-stratified metric ~2 days. Research interest only until gains justify it (ResMem +1.65 F1).

## Status log
- 2026-12-15 migrated from proposals/*/new-axis.md (3 papers)
