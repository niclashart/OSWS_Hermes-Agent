# New axis proposal — Credit Without Context: RAG Text-to-SQL Evaluation (arxiv-2612.11688)

- Paper: https://arxiv.org/abs/2612.11688
- Verdict: **not expressible** in RAG-NIMBF today.

## What RAG-NIMBF would need
A grounding-gated custom metric that separates retrieval success from model
recall in text-to-SQL (execution accuracy credited only when the required schema
context was retrieved), plus a text-to-SQL dataset adapter (schema + DB
execution harness). Metric itself is implementable as a `custom_metrics` plugin
without model calls; the dataset side needs a new adapter. Effort: M.
