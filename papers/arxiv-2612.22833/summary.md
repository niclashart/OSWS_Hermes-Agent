# BlitzRank++ with Decision Models: Effective Reranking at Lower Cost

arXiv: https://arxiv.org/abs/2612.22833 · Score: 8/10 · 2026-12-14

## Core idea
Decision models (return probabilities over explicit answer options, e.g. pplx-decider) work as strong zero-shot rerankers. Paired with BlitzRank++, an adaptive scheduling algorithm (candidate subsets, score gaps, cycle-breaking margin), they beat hosted pointwise rerankers at lower API cost.

## Key results (verbatim quotes)
> "Across TREC DL, BEIR, BRIGHT, and Mr. TyDi, the cheapest tested decision model, pplx-decider, exceeds Cohere Rerank 5 Pro and Voyage rerank-3, two hosted pointwise rerankers from fall 2026, by 1.8 and 0.6 points in four-benchmark average nDCG@10, respectively, at only 59% and 52% of their API cost" (Abstract)

> "prompt formulation and window size strongly affect reranking effectiveness (up to 10.4 points in mean DL nDCG@10). Across all six decision models, graded scoring outperforms yes/no scoring and setwise choice at every common tested window size" (Abstract)

## Rubric
A 2 · B 2 · C 1 · D 1 · E 1 — A=2: new reranker class (LLM decision-model reranking) for the Reranking axis; B=2: four benchmark panels, hosted commercial baselines; C=1: code release unclear from abstract; D=1: depends on hosted decision-model APIs; E=1: LLM-based reranking is a new provider in RAG-NIMBF (only cross-encoder `reranker_models` supported today).

## Relevance for RAG-NIMBF
Not expressible today: LLM rerankers are explicitly listed under "not expressible" (Reranking = cross-encoders only). Would need an LLM-reranker provider — a gap for the Reranking axis (window size / grading strategy as axis values).

## Status log
- 2026-12-16 screened
