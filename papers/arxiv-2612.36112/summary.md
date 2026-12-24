# Does Reinforcement-Learned Reasoning Make LLM Rerankers Generalise? A Reproducibility Study of Rank-R1 (arxiv-2612.36112)

**Source:** https://arxiv.org/abs/2612.36112 · **Score:** 7/10 · **Axis:** Reranking

## Core idea
Reproduces Rank-R1 (GRPO-trained Setwise LLM reranker) on one 24 GB GPU and tests it on temporal (TEMPO) and conversational (RECOR) retrieval against SFT.

## Key results (verbatim)
> "on BRIGHT the 14B GRPO model improves on SFT by .040 (reported: .038)" (Abstract)

> "Reasoning costs 16–24 times as many generated tokens" (Sec. 9)

> "shows no advantage over SFT except in RECOR's BRIGHT-derived domains" (Sec. 9)

## Rubric
- A 2: LLM setwise reranker, not supported yet
- B 2: TREC DL, BRIGHT, TEMPO, RECOR vs SFT and BM25
- C 0: artefacts 'will be archived with a DOI', no link
- D 2: single 24 GB GPU
- E 1: needs an LLM reranker provider

## Relevance for RAG-NIMBF
Reranking axis, LLM reranker gap.
