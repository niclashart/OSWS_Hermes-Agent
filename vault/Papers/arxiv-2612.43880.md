---
id: arxiv-2612.43880
title: "Auditing RAG and Agent-Memory Evaluations with Measured Error Rates"
authors: [Jason McInerney]
year: 2026
score: 9
rubric: {A: 2, B: 2, C: 2, D: 2, E: 1}
axis: [Evaluation]
status: screened
screened: 2026-12-30
source: https://arxiv.org/abs/2612.43880
pdf: https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.43880/paper.pdf
summary: https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.43880/summary.md
tags: [rag-radar, Evaluation]
---
# Auditing RAG and Agent-Memory Evaluations with Measured Error Rates

**Axis:** [[Evaluation]] · **Score:** 9/10 · [arXiv](https://arxiv.org/abs/2612.43880) · [PDF](https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.43880/paper.pdf)

## Core idea
ProvGauge audits an evaluation three ways: accuracy without documents (Regime), a judge panel plus answer-key check (Grader Audit), and comparison with flat retrieval at equal tokens (Lift). Error rates are measured on cases with known answers.

## Results
> "with 200 questions it detected a 10-point gain in 97% to 100% of replicates, and falsely found equivalence in 0.5%" (Abstract)

> "once the baselines also received the tokens that Mem0 spent building its memory, flat retrieval was 6 to 7 points more accurate" (Abstract)

> "half or more of its flags on real keys were false, so a person must review them" (Abstract)

## Rubric
A 2 · B 2 · C 2 · D 2 · E 1 — A: new evaluation protocol; B: several corpora (PMC case reports, LoCoMo and others), calibrated against known answers, flat-retrieval baselines; C: code linked, repo states Apache-2.0; D: README lists OpenAI-compatible endpoints incl. vLLM; paper itself used hosted models; E: new evaluation component

## Relevance for RAG-NIMBF
Evaluation protocol (equal-token baseline, judge panel); not expressible with current keys. `retrieval_mode: direct` covers only the closed-book part.

## Status log
- 2026-12-30 screened
