# Let the Request Read the Memory: Affordable Joint Computation for Implicit Memory Retrieval (ImpliRead)

**arXiv:** https://arxiv.org/abs/2612.20088 · 2026-12-12 · Shi et al.

## Core idea
Conversational-memory retrieval fails when the needed memory is relevant only by implication (knee surgery ↔ climbing request), since separate encoding cannot see the link and LLM rerankers cost a full pass per memory. ImpliRead writes each memory once as per-layer KV states of a frozen Qwen3-8B, then LoRA adapters on the request side perform two reads: a cheap "list read" screening blocks of up to 32 cached memories, then a "joint read" scoring survivors for reply-changing relevance. Also builds ImpliMem (9.4K requests, style-uniform memories, same-kind hard negatives) to remove style shortcuts in LoCoMo-Plus.

## Results
> "the reader answers 70.66% correctly with ImpliRead, against 44.34% with the strongest off-the-shelf model and 68.39% with Qwen3-Reranker-8B fine-tuned on ImpliMem, at 0.36x that reranker's latency and 0.10x its FLOPs" (Abstract)
> "a joint read nearly doubles the net MRR of the best separate-encoding score (.671 vs. .345)" (Introduction)

## Rubric
A 2 · B 2 · C 1 · D 2 · E 0 — new implicit-memory retrieval technique; multiple benchmarks (LoCoMo-Plus, InMind, ImpliMem) with strong baselines and ablations; Qwen3-8B + LoRA fits consumer GPU; code license unclear; KV-state retriever needs a new component class + training.

## Relevance for RAG-NIMBF
Not expressible: KV-state joint reads are neither an embedding model (sentence-transformers slot) nor a CrossEncoder reranker; would need a new retriever provider plus LoRA-trained adapters. → `new-axis.md` candidate.

## Status log
- 2026-12-15 screened (score 7, relevant)
