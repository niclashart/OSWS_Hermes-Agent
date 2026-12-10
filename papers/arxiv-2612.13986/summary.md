# MaxSim Is Not One Function: LIRK-Bench, a Benchmark of CPU Late-Interaction Kernels for ColBERT-Style Reranking

**arXiv:** https://arxiv.org/abs/2612.13986 · **Date:** 2026-12-10 · **Score:** 9/10
**Axis:** Reranking · Code: https://github.com/hcompai/late-interaction-kernels (doi:10.5281/zenodo.24983320)

## Core idea
Correctness-checked benchmark of CPU MaxSim kernels for ColBERT-style reranking; finds kernel choices that silently lose up to 21% nDCG@10 and releases a faster int4 kernel (sweet-maxsim).

## Key results (verbatim quotes)
> "the int4 rule loses up to 21% of its nDCG@10, and NumKong reaches about half of its exact score." (Abstract)

## Rubric score: 9/10
- A=2: clear new RAG technique / axis option
- B=2: multiple datasets, strong baselines
- C=2: open code/weights
- D=2: feasible on consumer GPU
- E=1: new component or provider needed

## Affected RAG-NIMBF axis
Reranking
