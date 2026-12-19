id: arxiv-2612.04967
title: "Diversity Is Measured, Not Assumed: Generating Memory Evaluations from Real Order Histories"
score: 7
date: 2026-12-19
source: https://arxiv.org/abs/2612.04967
---

# PantryBenchGen (arXiv 2612.04967) — Score 7/10

## Core idea
Pipeline (DoorDash) generating memory-evaluation benchmarks from real order histories, with questions constrained by up to five semantic axes; diversity measured (Vendi variety, coverage, complexity) instead of assumed; unsupported questions become abstention tests. Memory systems (Mem0, Letta) evaluated as black boxes via exported content + a fixed reader, isolating memory quality from agent harness.

## Key results (verbatim quotes)
- "On the Stockholm cohort, a Vendi count over sentence embeddings finds 7.6 distinct questions per 40 exported free draws, against 12.2 to 14.8 for constrained questions." (Abstract)
- "Across seven exported-content configurations, the one with the highest accuracy on answerable questions abstains correctly least often." (Sec. 6)
- "We find that without constraints from semantic axes, we observe diversity collapse in question-drafting which replicates in both a private cohort and DHRD." (Abstract)

## Rubric score: 7/10
- A 2 — benchmark-generation methodology with diversity metrics + abstention scoring; new for the Datasets/Evaluation axes.
- B 2 — replication across 3 LLM families (Claude Opus 5, GPT-5.6, Gemini 3.5 Flash) and 3 cities; ablation on constraints.
- C 2 — pipeline, DHRD run, Mem0/Letta artifacts released (CC BY-SA paper, open artifacts).
- D 2 — lightweight, no training.
- E 1 — memory-representation evaluation and Vendi diversity need new adapter + metric; not a config value today.

## Affected axis
Datasets (per nimbf-capabilities.md); diversity metrics and abstention scoring touch Evaluation.

## Fit-check hook
Not directly expressible: RAG-NIMBF has no memory-representation axis, no Vendi diversity metric, no axis-constrained question generation. Gap candidate: benchmark-generation / diversity-metric capability.
