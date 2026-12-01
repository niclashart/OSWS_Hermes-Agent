# 2611.37664 — Jev: Decision Models as Non-Generative Rerankers (Reproducibility Study)

**Link:** https://arxiv.org/abs/2611.37664 · 2026-11-27 · PDF in `papers/2611.37664/paper.pdf` · Code: https://github.com/alirezamirrokni/JevRerank

## Core idea
Benchmarks Jev, a non-generative decision model (calibrated probabilities over typed primitives, no text generation), as a zero-shot reranker against neural rerankers and generative LLMs on 14 datasets (TREC DL, BEIR, BRIGHT), mapping pointwise binary / pointwise graded / listwise selection paradigms to its primitives.

## Key results (verbatim)
> "Jev's pointwise graded mode (Score) achieves effectiveness comparable to GPT-4o-mini while delivering up to a 28x speedup and an 80% cost reduction." (Abstract)
> "list-based selection (Choice) fails catastrophically on datasets with long-tail passage distributions for both Jev and generative models, exposing fundamental vulnerabilities in listwise paradigms over long contexts." (Abstract)

## Rubric (7/10)
- A 1 — decision-model reranking is an incremental reranker option (LLM/API rerankers = known new-provider class).
- B 2 — 14 datasets, reproduced baselines, three paradigms, efficiency analysis.
- C 2 — code, prompts and run files released (MIT-style repo, GitHub).
- D 2 — non-generative scoring; GPT-4o-mini-class API cost.
- E 1 — Jev is a proprietary API decision model, not loadable as a sentence-transformers CrossEncoder → needs a new reranker provider.

## Affected axis
Reranking (new provider class: decision-model/API rerankers — not expressible today).

## Source data (retrieved 2026-12-01)
Abstract + arxiv.org/html/2611.37664.
