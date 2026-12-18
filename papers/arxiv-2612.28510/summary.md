# QMMR: Quantum-Inspired Redundancy Control for Retrieval-Augmented Generation (arxiv-2612.28510)

**Score: 8/10** · [arXiv](https://arxiv.org/abs/2612.28510) · screened 2026-12-18 · CC BY 4.0 (arXiv)

## Core idea
Compares redundancy-aware reranking variants (Classical MMR, QMMR-pure via SWAP test, QMMR-inspired density matrix) against a relevance-only BGE baseline in a retrieve-then-rerank pipeline for query-focused multi-document summarisation. QMMR-inspired runs on classical hardware (density-matrix representation); QMMR-pure needs a quantum SWAP test.

## Results
> "all redundancy-aware strategies reduce semantic redundancy with respect to the relevance-only baseline, by up to 35.9% in the extractive setting and up to 46.5% in the abstractive one, at the cost of a moderate drop in BERTScore." (Abstract)
> "Classical MMR loses the least quality in most settings and offers the best balance in most abstractive ones." (Abstract)

## Rubric
A 2 · B 2 · C 1 · D 2 · E 1 — new diversity/redundancy reranking technique (A); six datasets with ablations (B); no code link found, arXiv open (C); classical variants run on CPU (D); E=1: RAG-NIMBF has `retrieval_strategy: mmr` with `retrieval_mmr_lambda`, but the pipeline is query-focused summarisation with a redundancy metric — redundancy measurement as an evaluation metric is not expressible (custom metric adapter would be needed).

## Relevance for RAG-NIMBF
Partially expressible: MMR variants map to `retrieval_strategy: mmr`, but "semantic redundancy reduction" as an outcome metric is missing → related to the context-compression-selection / Evaluation gaps. Logged as evidence for the weekly fit check.

## Status log
- 2026-12-18 screened
