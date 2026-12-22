---
id: hf-Linkup-Platform_linkup-racine-late-xs
title: "Linkup-Platform/linkup-racine-late-xs (17M late-interaction embedder, apache-2.0)"
score: 8
date: 2026-12-22
source: https://huggingface.co/Linkup-Platform/linkup-racine-late-xs
---

# Linkup-Platform/linkup-racine-late-xs (17M late-interaction embedder, apache-2.0) — Score 8/10

## Core idea
17M-parameter (3.9M non-embedding) multi-vector retriever; tiny model with competitive BEIR-15 nDCG@10 vs 17M-33M late-interaction peers.

## Reported numbers (verbatim, model card)
> "a 17M encoder (3.9M non-emb) trained from scratch with BM25 text normalization, designed for efficient retrieval" (model card, TL;DR). Card reports BEIR-15 54.9 and MTEB(eng,v2) Ret. 55.9 (xs, last column).

## Rubric
A1 much smaller at good quality but late-interaction niche; B2 BEIR/MTEB with peers; C2 Apache-2.0 + ST; D2 17M; E1 multi-vector needs late-interaction provider.

## Ready-to-use slot
`embedding_models: huggingface:Linkup-Platform/linkup-racine-late-xs`

## Fit-check hook
Expressible as one-axis embedder swap vs current default embedder (see Existence/E note in rubric).
