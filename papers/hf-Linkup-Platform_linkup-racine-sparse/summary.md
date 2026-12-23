---
id: hf-Linkup-Platform_linkup-racine-sparse
title: "Linkup-Platform/linkup-racine-sparse (150M SPLADE retriever, apache-2.0)"
score: 9
date: 2026-12-23
source: https://huggingface.co/Linkup-Platform/linkup-racine-sparse
---

# Linkup-Platform/linkup-racine-sparse (150M SPLADE retriever, apache-2.0) — Score 9/10

## Core idea
150M learned sparse (SPLADE) retriever with 50.4k-dim lexical vectors, trained from scratch on BM25-normalized text, up to 8,192 tokens, English.

## Reported numbers (verbatim, model card)
> "Racine-sparse achieves strong performance across benchmarks, such as BEIR-13 at 59.3 (BEIR-15 at 57.0, 74.8 R@100), RELEVER at 36.8 and Finance at 75.1." (model card, TL;DR)

Size 150M class, license Apache 2.0. No `mteb` link provided.

## Rubric
A 2 · B 2 · C 2 · D 2 · E 1. A: learned sparse retrieval is not expressible today. B: BEIR with SPLADE-v3/SPARSEUP baselines (own numbers; BEIR-15 57.0 vs SPARSEUP-v2 57.2, evaluated at q128/d512). C: Apache-2.0 weights. D: 150M. E: needs a `SparseEncoder` provider and sparse index.

## Affected axis
Retrieval

## Slot line (from collector)
`embedding_models: huggingface:Linkup-Platform/linkup-racine-sparse`

The collector slot line is not usable: this is a `SparseEncoder`, not a dense embedder. It needs a learned-sparse retrieval strategy (and `trust_remote_code`).
