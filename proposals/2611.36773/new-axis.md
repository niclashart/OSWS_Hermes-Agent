# New-axis proposal — arXiv:2611.36773

**Paper:** "ShieldRAG: A Robust RAG Defense Framework Against Complex Corpus-Poisoning Attacks" — vault note [[2611.36773]], screened 2026-12-01, score 7/10.

## What the paper shows
Multi-stage defense: filter pseudo-relevant docs, per-document candidate answers, candidate-specific multi-perspective re-retrieval, LLM-filtering of conflicting content; plus a mixed-poisoning evaluation framework. Quote (Abstract): "ShieldRAG achieves competitive robustness against both single-method poisoning attacks and complex mixed poisoning involving multiple attack methods."

## Why not expressible in RAG-NIMBF today
No poisoning axis exists: there is no way to inject adversarial documents into a dataset corpus, and no defense stage (filter / re-retrieve / consistency filter) in the pipeline.

## What RAG-NIMBF would need
- Dataset option `corpus_poisoning: <rate, method>` in the dataset adapters (poisoned corpus variants).
- Pipeline flag `defense_shieldrag: <bool>` with the four defense stages; robustness metrics (attack success rate) as a custom metric.

## Estimated effort
Medium–Large (~1–2 weeks): poisoning transforms are dataset-adapter work; the defense chain is a new query-stage component.
