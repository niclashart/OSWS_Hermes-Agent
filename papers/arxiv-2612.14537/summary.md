# Beyond Hallucinated References: A Benchmark of RAG and Agentic Approaches for Claim Verification

**arXiv:** https://arxiv.org/abs/2612.14537 · **Date:** 2026-12-10 · **Score:** 8/10
**Axis:** Datasets · Code: https://github.com/vllm-project/vllm (infra only; benchmark code not released as dedicated repo)

## Core idea
Benchmark of citation-grounded claim verification (real but misused sources) comparing standard RAG vs agentic iterative retrieval across three datasets and four LLMs; agentic retrieval is not universally better.

## Key results (verbatim quotes)
> "Increasing retrieval depth does not reliably improve Macro-F1 on the harder datasets, indicating that quantity of evidence alone is not the limiting factor." (Abstract)

## Rubric score: 8/10
- A=2: clear new RAG technique / axis option
- B=2: multiple datasets, strong baselines
- C=1: code present, license/repo incomplete
- D=2: feasible on consumer GPU
- E=1: new component or provider needed

## Affected RAG-NIMBF axis
Datasets
