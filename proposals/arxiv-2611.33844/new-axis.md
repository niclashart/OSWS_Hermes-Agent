# New-axis proposal — arXiv:2611.33844

**Paper:** "When Rerankers Work Together: Better and Faster Reranking without Joint Training" (arXiv:2611.33844) — vault note [[arxiv-2611.33844]], screened 2026-11-26, score 8/10.

## What the paper shows
Heterogeneous reranker cascades without joint training: cacheable coarse scorers (Cache-Pointwise, Cache-Shapley) prune candidates before a final CrossEncoder/Provence/ColBERTv2. Quote (Abstract): "On NoLiMa 32K with Gemma, inserting these scorers before CrossEncoder or Provence improves answer accuracy by 4.02-9.43 percentage points while accelerating online pruning by 1.57-1.88x relative to the corresponding reranker alone." Also: "a cascade can outperform its final reranker alone while underperforming its coarse selector alone."

## Why not expressible in RAG-NIMBF today
`reranker_models` is a single slot with one model; there is no way to express a cascade of two scorers with per-stage candidate budgets (e.g. 100 → 20 → 5) or cacheable first-stage scores.

## What RAG-NIMBF would need
- `reranker_models` accepts a list (cascade) with `reranker_stage_budgets: [100, 20]`, executed sequentially; scores of the coarse stage can be cached per corpus version.
- Longer term: late-interaction / LLM reranker providers (ColBERT, Provence) as additional cascade-final options — same gap as SOARS [[arxiv-2611.32917]] and breadbowl-embed.

## Estimated effort
Medium (~1 week): reranker pipeline change from single model to ordered list; the `Reranker` protocol stays, orchestration adds budgets and caching.
