---
id: hf-Linkup-Platform_linkup-racine-late
title: "Linkup-Platform/linkup-racine-late (149M late-interaction embedder, apache-2.0)"
score: 8
date: 2026-12-22
source: https://huggingface.co/Linkup-Platform/linkup-racine-late
---

# Linkup-Platform/linkup-racine-late (149M late-interaction embedder, apache-2.0) — Score 8/10

## Core idea
149M ColBERT-style multi-vector retriever (ModernBERT-style, BM25 text normalization), strong BEIR-15 nDCG@10 among ~150M late-interaction encoders.

## Reported numbers (verbatim, model card)
> "a 150M encoder trained from scratch with BM25 text normalization, designed for efficient retrieval: 2× faster encoding" (model card, TL;DR). BEIR-15, MTEB(eng,v2) Ret., CURE, MIRACL, MLDR tables vs peers in card.

## Rubric
A1 niche late-interaction option; B2 BEIR/MTEB + many domain sets with peer baselines; C2 Apache-2.0 + ST MultiVectorEncoder; D2 149M; E1 multi-vector needs a late-interaction provider.

## Ready-to-use slot
`embedding_models: huggingface:Linkup-Platform/linkup-racine-late`

## Fit-check hook
Expressible as one-axis embedder swap vs current default embedder (see Existence/E note in rubric).
