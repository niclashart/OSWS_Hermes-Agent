---
id: arxiv-2612.45640
title: "A Second Look at System One: What Reranking Benchmarks Miss"
score: 7
date: 2026-12-30
source: https://arxiv.org/abs/2612.45640
---

# A Second Look at System One: What Reranking Benchmarks Miss — Score 7/10

## Core idea
Reproduces a comparison of dedicated rerankers against "System One" decision models and tests how much unjudged passages distort it, using a calibrated LLM panel and a text-free placebo. Also shows that the question wording given to a decision model changes multi-hop recall.

## Key results (verbatim)
> "A dedicated reranker beat the decision model Kev on all ten collections." (Abstract)

> "A calibrated panel of two language models closed 51-58% of the average gap, depending on the ranking prompt. A text-free placebo based on top-ten membership closed 76-82%." (Abstract)

> "Asking the decision model Decider for \"needed\" rather than \"relevant\" evidence raised complete-chain recall on held-out MuSiQue questions from 58.7% to 73.2%." (Abstract)

## Rubric
A 2 · B 2 · C 0 · D 2 · E 1
- A: new reranker type and evaluation caveat
- B: ten collections with reranker baselines
- C: no own code link found; only third-party repos
- D: 8B reranker/decision models
- E: needs decision-model reranker provider or judged-pool handling

## Affected axis
Reranking


