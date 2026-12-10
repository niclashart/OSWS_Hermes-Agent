# AtFree: Evidence Selection Before Prefill for Long-Context LLM Inference

**arXiv:** https://arxiv.org/abs/2612.14279 · **Date:** 2026-12-10 · **Score:** 8/10
**Axis:** New-Techniques · Code: https://github.com/GGnhbd/AtFree

## Core idea
Attention-free input-side selector removes low-utility context before prefill using offline-trained rankers deployable on CPU; 95% score retention in all 17 backbone-dataset pairs, largest TTFT speedup in 15.

## Key results (verbatim quotes)
> "AtFree is empirically feasible under a 95% score-retention criterion relative to Full Prompt in all 17 backbone--dataset pairs and records the largest observed end-to-end time-to-first-token (TTFT) speedup in 15." (Abstract)

## Rubric score: 8/10
- A=2: clear new RAG technique / axis option
- B=2: multiple datasets, strong baselines
- C=1: code present, license/repo incomplete
- D=2: feasible on consumer GPU
- E=1: new component or provider needed

## Affected RAG-NIMBF axis
New-Techniques
