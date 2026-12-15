# New axis proposal — ALEX: Complexity-Aware Routing + Coherence-Driven Evidence Optimization (arxiv-2612.14550)

- Paper: https://arxiv.org/abs/2612.14550
- Verdict: **not expressible** in RAG-NIMBF today.

## What RAG-NIMBF would need
Two-stage adaptive pipeline: a complexity classifier routing queries to
specialized workflows, and set-level evidence optimization (supplementation +
pruning driven by coherence). "ALEX outperforms the best baseline by 8.95 and
5.49 percentage points in accuracy" (Abstract). Needs: a `query_router` axis
(rule/none/LLM-classifier) and a set-level evidence-refinement loop component.
Effort: L.
