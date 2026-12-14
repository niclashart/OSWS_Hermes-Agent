# New axis proposal — Noesis: Enterprise Retrieval Without Confabulation (arxiv-2612.13449)

- Paper: https://arxiv.org/abs/2612.13449
- Verdict: **not expressible** in RAG-NIMBF today.

## What RAG-NIMBF would need
A numerical-traceability metric ("share of correct answers whose every number is
traceable to source") as a custom metric, and an adapter for the deterministic
first-stage verification architecture (patent pending, closed). Needs:
`custom_metrics` plugin for number-source traceability + golden-answer
certification protocol in evaluation. Effort: M (metric) / n.a. (closed system).
