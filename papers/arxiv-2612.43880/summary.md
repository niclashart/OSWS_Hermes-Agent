---
id: arxiv-2612.43880
title: "Auditing RAG and Agent-Memory Evaluations with Measured Error Rates"
score: 9
date: 2026-12-30
source: https://arxiv.org/abs/2612.43880
---

# Auditing RAG and Agent-Memory Evaluations with Measured Error Rates — Score 9/10

## Core idea
ProvGauge audits an evaluation three ways: accuracy without documents (Regime), a judge panel plus answer-key check (Grader Audit), and comparison with flat retrieval at equal tokens (Lift). Error rates are measured on cases with known answers.

## Key results (verbatim)
> "with 200 questions it detected a 10-point gain in 97% to 100% of replicates, and falsely found equivalence in 0.5%" (Abstract)

> "once the baselines also received the tokens that Mem0 spent building its memory, flat retrieval was 6 to 7 points more accurate" (Abstract)

> "half or more of its flags on real keys were false, so a person must review them" (Abstract)

## Rubric
A 2 · B 2 · C 2 · D 2 · E 1
- A: new evaluation protocol
- B: several corpora (PMC case reports, LoCoMo and others), calibrated against known answers, flat-retrieval baselines
- C: code linked, repo states Apache-2.0
- D: README lists OpenAI-compatible endpoints incl. vLLM; paper itself used hosted models
- E: new evaluation component

## Affected axis
Evaluation

Code: https://github.com/ProvSight/ProvGauge
