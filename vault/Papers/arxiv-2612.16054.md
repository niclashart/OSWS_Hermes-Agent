---
id: arxiv-2612.16054
title: "A Four-Layer Neurosymbolic Hyperontology Architecture for Local Retrieval-Augmented Generation"
authors: [Christian Efraín Maldonado-Sifuentes, Olga Kolesnikova, Grigori Sidorov, Alexander Gelbukh, Ildar Batyrshin]
year: 2026
score: 8
rubric: {A: 2, B: 1, C: 2, D: 2, E: 1}
axis: [New-Techniques]
status: fit
gap: graph-retrieval
screened: 2026-12-11
source: https://arxiv.org/abs/2612.16054
pdf: https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.16054/paper.pdf
summary: https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.16054/summary.md
tags: [rag-radar, New-Techniques]
---
# A Four-Layer Neurosymbolic Hyperontology Architecture for Local Retrieval-Augmented Generation

**Axis:** [[New-Techniques]] · **Score:** 8/10 · [arXiv](https://arxiv.org/abs/2612.16054) · [PDF](https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.16054/paper.pdf)

## Core idea
Local RAG over a four-layer symbolic hyperontology (syntactic n-grams + PSD Soft Cosine, MTT Lexical Functions, n-ary hyperedges with polarity-preserving merging, CRT congruence indexing with token-budgeted pruning). LLM frozen; runs on Ollama models.

## Results
> "On standard PubMedQA, the full four-layer model achieves ≈94% Blind Judge Faithfulness, ≈96% Clinical Correctness, and 100% Decision Accuracy, outperforming both Okapi BM25 (≈82%/82%/83%) ... while collapsing 95% bootstrap confidence intervals from ±25% to ±3%." (Abstract)
> "On multi-hop cross-study synthesis, four-layer retrieval reaches 91.7% correctness (+10.0 points over BM25)." (Abstract)

## Rubric
A 2 · B 1 · C 2 · D 2 · E 1 — strong ablation design but pilot corpus only N=6 articles; Apache-2.0 code, local Ollama; graph/n-ary retrieval not expressible in RAG-NIMBF.

## Relevance for RAG-NIMBF
Not expressible today (Graph RAG is on the not-expressible list) → candidate new axis "Structured-Retrieval"; impl-check candidate for a graph-retrieval adapter.

## Status log
- 2026-12-11 screened
- 2026-12-15 gap → [[graph-retrieval]]
