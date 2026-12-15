# New axis proposal — Budgeted Multi-Hop QA: When Evidence Metrics Disagree (arxiv-2612.09880)

- Paper: https://arxiv.org/abs/2612.09880
- Verdict: **not expressible** in RAG-NIMBF today.

## What RAG-NIMBF would need
Token-budgeted, source-bound evidence accounting: metrics that score evidence
selection under an explicit token budget and that detect when standard evidence
metrics disagree. RAG-NIMBF has hit@k/nDCG/gold-doc metrics but no budget axis
or source-bound evidence metric. Needs: `evidence_token_budget` config key +
budgeted-evidence custom metric. Effort: M.
