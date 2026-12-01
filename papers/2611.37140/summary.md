# 2611.37140 — The Resolution Blind Spot: Proxy Metrics and LLM-as-a-Judge in Low-Resource Fine-Tuning (incl. retrieval audit)

**Link:** https://arxiv.org/abs/2611.37140 · 2026-11-27 · PDF in `papers/2611.37140/paper.pdf` · Toolkit: sft-audit (released, CPU-only)

## Core idea
Forensic audit of a 10-checkpoint QLoRA pipeline plus a bge-small→bge-large retrieval upgrade. Shows proxy metrics and underpowered LLM judges mask catastrophic forgetting and reject Pareto-superior models; and that naive self-prefix retrieval testing inverts embedding-model rankings.

## Key results (verbatim)
> "naive self-prefix testing falsely ranks bge-large -9.7 pp below bge-small, while 934 natural queries yield a null gap (p=0.5195) at 14.7x-15.9x compute cost." (Abstract)
> "near model parity, position-flip rates climb from 11.8% to 21.5%, inflating the 80%-power MDE of N=144 to 13.1-13.7 pp (realistic +5 pp gains require N=983 prompts)." (Abstract)
> "We release sft-audit, a lightweight CPU-only four-gate auditing toolkit." (Abstract)

## Rubric (8/10)
- A 2 — evaluation-methodology result directly applicable to RAG-NIMBF's Evaluation axis (embedding-comparison pitfalls, judge power analysis).
- B 2 — McNemar tests, power analysis, contamination audit, 934-query retrieval benchmark.
- C 2 — sft-audit toolkit released (CPU-only).
- D 2 — 8 GB GPU pipeline, CPU-only toolkit.
- E 1 — methodology/audit guidance, not a config value; would shape how embedding axes are compared.

## Affected axis
Evaluation (embedding-comparison methodology; judge-resolution limits).

## Source data (retrieved 2026-12-01)
Abstract + arxiv.org/html/2611.37140.
