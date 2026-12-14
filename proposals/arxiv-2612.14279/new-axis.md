# New axis proposal — AtFree: Evidence Selection Before Prefill (arxiv-2612.14279)

- Paper: https://arxiv.org/abs/2612.14279
- Verdict: **not expressible** in RAG-NIMBF today.

## What RAG-NIMBF would need
Input-side context compression before prefill with offline-trained CPU-rankers,
independent of attention scores ("95% score-retention ... in all 17
backbone--dataset pairs", Abstract). Context compression/selection under a token
budget is explicitly on the not-expressible list. Needs: `context_selector`
stage between retrieval/reranking and generation with a retention-rate config,
plus TTFT reporting in the efficiency axis. Effort: M.
