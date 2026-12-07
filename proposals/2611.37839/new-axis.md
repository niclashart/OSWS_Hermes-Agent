# New-axis proposal — arXiv:2611.37839

**Paper:** "A Single Pass Captures the Gain of Document Assessment in Retrieval-Augmented Generation" — vault note [[2611.37839]], screened 2026-12-01, score 8/10.

## What the paper shows
Matched-protocol study of LLM document assessment before generation: one relevance-judgment pass captures the entire gain; repeated judgments, extra assessor roles and answer voting multiply LLM calls without reliable further gain. Quote (Abstract): "The gain comes chiefly from which documents enter the context and tends to be largest under tight budgets."

## Why not expressible in RAG-NIMBF today
LLM-based reranking / assessment is explicitly not expressible (only cross-encoder `reranker_models` exist); there is no assessment-pass count or context-budget axis tied to an LLM judge.

## What RAG-NIMBF would need
- New reranker provider `llm_pointwise` (LLM scores each candidate, one pass); config keys `reranker_llm_model` (reuse `llm_models`), `assessment_passes` (fixed = 1 per the paper's finding), `context_token_budget`.

## Estimated effort
Small–Medium (~3–5 days): a provider class in `benchmark/reranker.py` plus two config keys; the paper's negative result says to implement only the single-pass variant.
