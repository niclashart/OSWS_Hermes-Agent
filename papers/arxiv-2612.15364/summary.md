# DP-RAG: Dual-Database Document Supply-Chain Poisoning in Retrieval-Augmented Generation

**arXiv:** https://arxiv.org/abs/2612.15364 · **Date:** 2026-12-10 · **Score:** 8/10
**Axis:** Evaluation · Code: https://github.com/langchain-ai/langchain (framework demo only; no dedicated repo found)

## Core idea
Framework with parallel clean and poisoned vector stores that isolates document supply-chain poisoning under black-box constraints and measures it with retrieval rank, semantic divergence, ASR and Elo.

## Key results (verbatim quotes)
> "DP-RAG achieves a 91.5% mean Attack Success Rate(ASR), 100% top-k retrieval penetration, an average poison retrieval rank of 1.4, and a +202 Elo rating displacement toward compromised outputs." (Abstract)

## Rubric score: 8/10
- A=2: clear new RAG technique / axis option
- B=2: multiple datasets, strong baselines
- C=1: code present, license/repo incomplete
- D=2: feasible on consumer GPU
- E=1: new component or provider needed

## Affected RAG-NIMBF axis
Evaluation
