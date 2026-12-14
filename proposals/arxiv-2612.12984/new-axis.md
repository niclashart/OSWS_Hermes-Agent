# New axis proposal — Biolab at TREC 2026 RAG Track: Evidence Preparation After Retrieval (arxiv-2612.12984)

- Paper: https://arxiv.org/abs/2612.12984
- Verdict: **not expressible** in RAG-NIMBF today.

## What RAG-NIMBF would need
A context-preparation stage between reranker and generator (claim extraction /
evidence compression); context compression is explicitly not expressible. The
paper's design rule — "generator capacity dominates context preparation" —
suggests the useful NIMBF grid is generator size × context-prep on/off once the
stage exists. Needs: `context_preparation` config key + a compression component.
Effort: M.
