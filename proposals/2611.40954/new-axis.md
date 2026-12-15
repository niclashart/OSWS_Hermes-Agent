# New-axis proposal — arXiv:2611.40954

**Paper:** "Compare Before You Pack: Single-Pass Joint Evidence Selection for Long-Term Conversational Memory" — vault note [[2611.40954]], screened 2026-12-02, score 9/10.

## What the paper shows
Vernier, a trained 1.7B evidence selector between frozen retrieval and the reader: encodes query + all retrieved turns in one prefill pass with a bidirectional set head, then exact budget-constrained packing. Quote (Abstract): "Vernier beats offline builders by ≥+7.7 pp on LongMemEval-S with zero LLM builds"; "outperforms full-budget reranking by +2.5-2.8 pp on LongMemEval-S/M using 50%-57% fewer tokens."

## Why not expressible in RAG-NIMBF today
Not a cross-encoder (set-level, bidirectional, budget-constrained packing) — outside `reranker_models`; and no token-budget context-packing axis exists.

## What RAG-NIMBF would need
- New component class `context_selector` (set-aware selector models) with config key `context_selector_models: huggingface:<id>` and `context_token_budget`; conversational-memory dataset adapter (LongMemEval).

## Estimated effort
Medium (~1 week): selector provider + budget packing logic; LongMemEval adapter is the larger half.
