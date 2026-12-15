# MSFC: Learning Utility-Aware Context Selection for Tool Calling in Large Language Models

**arXiv:** https://arxiv.org/abs/2612.20687 · 2026-12-13

## Core idea
For frozen-LLM function calling, retrieved in-context demonstrations selected by semantic similarity often don't help produce correct calls. MSFC retrieves candidates from a demonstration memory bank, then reranks them with a learned utility reranker targeting structured-call correctness (function-name + argument grounding), and inserts the top-k into a structured prompt. Introduces a pooled benchmark from ToolACE, Hammer, xLAM with Acc-L0 (exact match) and Acc-L1 (argument-level) metrics.

## Results
> "Across three Qwen3.5 model sizes, MSFC scores higher on both metrics than Zero-Memory, Static-Memory, Dense-Select, Sparse-Select (BM25), and the two cluster-based baselines. On Qwen3.5-9B, selecting four demonstrations yields higher scores than selecting one or eight from a pool of 32 candidates." (Abstract)
> "MSFC vs. Dense-Select | 0.6211 | 0.6339 | +0.0128 | ..." (Appendix B, Table 7)

## Rubric
A 1 · B 2 · C 1 · D 2 · E 1 — tool-calling demonstration selection is RAG-adjacent (retrieval + reranking of memory items), not a core RAG axis; strong evidence; license not stated; runs on consumer GPU (Qwen3.5-9B); learned utility reranker would be a new component.

## Relevance for RAG-NIMBF
Marginal: the retrieve-then-rerank pattern maps conceptually to Reranking, but NIMBF's Reranking axis is answer-evidence cross-encoders, not demonstration-utility scorers — no config value to change today.

## Status log
- 2026-12-15 screened (score 7, relevant)
