# New axis proposal — MaxSim Is Not One Function: LIRK-Bench (arxiv-2612.13986)

- Paper: https://arxiv.org/abs/2612.13986
- Verdict: **not expressible** in RAG-NIMBF today.

## What RAG-NIMBF would need
CPU late-interaction (ColBERT-style MaxSim) reranking kernels are a new reranker
provider; kernel choice (exact vs int4 approximations) silently moves nDCG@10 by
up to 21% ("the int4 rule loses up to 21% of its nDCG@10", Abstract), so
`reranker_kernel` would be a measurable sub-axis. Needs: a `late_interaction`
reranker provider (multi-vector index + MaxSim scorer) and a kernel/precision
config key. Effort: L.
