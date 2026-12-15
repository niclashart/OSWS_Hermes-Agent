# New-axis proposal — arXiv:2611.41053

**Paper:** "A Multi-Layer Reference-Free Completeness Framework for Retrieval Tuning in ESG KPI Extraction" — vault note [[2611.41053]], screened 2026-12-02, score 7/10.

## What the paper shows
Reference-free configuration selection: a multi-layer completeness metric (response-level, field-level for structured outputs, disclosure-conditional, refusal taxonomy) to compare chunk-size/top-k settings without annotated answers. Quote (Abstract): "retrieval parameters materially affect completeness and cost, and that the proposed framework provides a practical way to compare configurations without annotated reference answers."

## Why not expressible in RAG-NIMBF today
RAG-NIMBF's LLM-judge metrics (RAGAS) are reference-based; there is no reference-free completeness metric and no structured-output field-level scoring.

## What RAG-NIMBF would need
- Custom metric plugin `completeness_reference_free` (response-level + optional field schema) following the existing `custom_metrics` interface; refusal detection already exists and can serve as one layer.

## Estimated effort
Small (~3–4 days): one custom metric class + judge prompt + per-layer aggregation.
