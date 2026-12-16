# Query Likelihood, Three Decades Later (tQL)

arXiv: https://arxiv.org/abs/2612.25077 · Score: 7/10 · 2026-12-15

## Core idea
Revisits classic query-likelihood retrieval with modern decoder-only LMs: tQL estimates Pr(Q|D) directly as the sum of query-token log-probabilities given document + prompt in a single forward pass. Applied as (1) the weighting component in relevance models RM1/RM3 (pseudo-relevance feedback) and (2) a standalone unsupervised pointwise reranker, using a 0.6B "pure" pre-trained LM (Project Greenhouse Gaggle, fully open).

## Key results (verbatim quotes)
> "Using a 'pure' transformer LM with just 0.6B parameters, we show that tQL can (1) substantially improve the estimation of relevance-based LMs and (2) serve as an effective unsupervised pointwise reranker." (Abstract)

> "tQL substantially improves the estimation of relevance-based LMs: Our experiments demonstrate that simply using tQL to weight feedback documents in lieu of 'classic' unigram LMs substantially improves retrieval effectiveness, boosting average nDCG@10 across all four combinations of first-stage retriever (BM25 or QL) and relevance model (RM1 or RM3)." (Sec. 1)

> "We find that when estimating relevance-based LMs with tQL, interpolation offers little additional benefit, as the RM1 approach is effective 'as is.'" (Sec. 1)

## Rubric
A 2 · B 2 · C 1 · D 2 · E 1 — A=2: unsupervised LM-based reranking + pseudo-relevance feedback, new RAG-technique option; B=2: multiple retrievers/models, ablations on backbone size; C=1: built on fully open Gaggle LMs, but tQL code release not clearly stated; D=2: 0.6B LM, consumer-GPU; E=1: tQL reranking needs a new provider (score = token log-probs, not a cross-encoder); RM1/RM3-style relevance feedback is a query-expansion mechanism not in the config.

## Relevance for RAG-NIMBF
Not expressible today: LLM/log-prob reranking = new provider under Reranking; PRF (RM1/RM3 with transformer-scored feedback) = query-expansion axis missing (only HyDE/multi-hop exist). Gap candidates: `llm-reranking`, `pseudo-relevance-feedback`.

## Status log
- 2026-12-16 screened
