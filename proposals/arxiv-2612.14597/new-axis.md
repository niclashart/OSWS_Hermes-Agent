# New axis proposal — Exact Request Reuse for Regression Testing in RAG (arxiv-2612.14597)

- Paper: https://arxiv.org/abs/2612.14597
- Verdict: **not expressible** in RAG-NIMBF today (harness feature, not an axis value).

## What RAG-NIMBF would need
Regression-test rerun protocol that reuses previous generation output when the
post-update request is byte-identical; "saved 81 of 172 post-update generations
(47.1%) and recovered all 11 archived regressions" (Abstract). Needs: an
evaluation-stage request cache keyed on (corpus version, config hash, prompt) with
a `rerun_policy: full | reuse_exact` config key in the orchestration layer.
Effort: M.
