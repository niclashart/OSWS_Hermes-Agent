# Exact Request Reuse for Regression Testing in Retrieval-Augmented Generation

**arXiv:** https://arxiv.org/abs/2612.14597 · **Date:** 2026-12-10 · **Score:** 9/10
**Axis:** Evaluation · Code: none found in paper

## Core idea
Retest protocol after document updates: rebuild post-update requests, reuse previous output on exact match, score against current reference; reproduces full-rerun regression decisions and cuts generation cost.

## Key results (verbatim quotes)
> "A replay of six Go, pandas, and CPython release transitions saved 81 of 172 post-update generations (47.1%) and recovered all 11 archived regressions." (Abstract)

## Rubric score: 9/10
- A=2: clear new RAG technique / axis option
- B=2: multiple datasets, strong baselines
- C=1: code present, license/repo incomplete
- D=2: feasible on consumer GPU
- E=2: small plug-in / config value

## Affected RAG-NIMBF axis
Evaluation
