# New axis proposal — ProofKV: Evidence Chains as Reusable KV Memory (arxiv-2612.14415)

- Paper: https://arxiv.org/abs/2612.14415
- Verdict: **not expressible** in RAG-NIMBF today.

## What RAG-NIMBF would need
Evidence-chain composition at retrieval time plus KV-cache-level context
selection under a byte budget before prefill ("+13.32 F1 over same-scorer
independent ranking and +19.33 over LLMLingua-2 at identical token counts",
Abstract). Context compression/selection under a token budget is on the
not-expressible list; KV-cache prefill control goes beyond it. Needs:
`context_budget` selection stage + chain-completeness ranker + decoder-side KV
integration. Effort: L.
