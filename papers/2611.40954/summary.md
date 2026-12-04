# Compare Before You Pack: Single-Pass Joint Evidence Selection for Long-Term Conversational Memory

arXiv:2611.40954 · Score 9/10 · Axis: New-Techniques (context/evidence selection under token budget)

## Core idea
Vernier is a trained 1.7B evidence selector that sits between frozen retrieval and the reader in long-term conversational RAG. Instead of scoring turns pointwise, it encodes the query and all retrieved turns in a single prefill pass with a bidirectional "set head" (turns see each other), then does exact budget-constrained packing under one fixed threshold — resolving state updates, multi-turn links, and near-duplicate traps that break top-k retrieval, without any offline LLM memory construction.

## Results (verbatim quotes)
> "Evaluated zero-shot across five readers and four benchmarks up to 1.5M tokens, Vernier beats offline builders by ≥+7.7 pp on LongMemEval-S with zero LLM builds." (Abstract)
> "It also outperforms full-budget reranking by +2.5-2.8 pp on LongMemEval-S/M using 50%-57% fewer tokens, matching end-to-end latency on LongMemEval-S." (Abstract)
> "Vernier scores 32 turns jointly in 54 ms and packs 5 turns in 404 tokens (−79%)" (Fig. 1)

## Rubric
A 2 · B 2 · C 2 · D 2 · E 1 — set-level evidence selection under a token budget is a new technique beyond existing axes; strong multi-benchmark evidence; code (github.com/Beichen-Hg/Vernier) + HF weights, CC BY 4.0; 1.7B backbone fits consumer GPU; needs a new selector component in the pipeline.

## Relevance for RAG-NIMBF
Context compression / selection under a token budget is explicitly listed as not expressible today. A future axis would need a `context_selector` slot (provider + budget + threshold) between reranker and prompt. Vault: [[New-Techniques]].

## Status log
- 2026-12-04 screened
