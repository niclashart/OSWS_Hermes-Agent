# New axis proposal — SpreadRAG: Evidence Spread as a Difficulty Axis (arxiv-2612.14861)

- Paper: https://arxiv.org/abs/2612.14861
- Verdict: **not expressible** in RAG-NIMBF today.

## What RAG-NIMBF would need
Spread-controlled dataset adapter: queries stratified by angular radius
enclosing gold passages, so recall is reported per spread bucket. "a
Wikipedia-based stress test with 31,089 audited queries and broad spread
variation within each evidence count" (Abstract). Needs: dataset adapter that
computes/labels spread at load time + `difficulty_stratification` reporting in
evaluation. Effort: M.
