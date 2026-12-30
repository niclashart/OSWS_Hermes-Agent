---
id: hf-minishlab_blink-code-16M
title: "minishlab/blink-code-16M (16M static code embedder, MIT)"
score: 9
date: 2026-12-30
source: https://huggingface.co/minishlab/blink-code-16M
---

# minishlab/blink-code-16M (16M static code embedder, MIT) — Score 9/10

## Core idea
Static (no-transformer) code-retrieval embedder, 62,500 x 256 token table (16.0M parameters, 64MB float32), mean pooling; distilled from CodeRankEmbed with Model2Vec.

## Reported numbers (verbatim, model card)
> "it's the same size and better on every benchmark we measured, improving CoIR from 40.67 to 46.82."

> "| **blink-code-16M** | **34.67** |" vs "| BM25 | 29.90 |" (RTEB(Code) mean, nDCG@10)

> "The combination adds 2.54 points on CoIR, 1.33 on RTEB(Code) and 5.13 on CodeEditSearch over blink-code-16M alone." (combined with BM25)

No `mteb` leaderboard link in the inbox item; scores are stated as computed with mteb 2.27.1.

## Rubric
A 1 (code domain only) · B 2 (CoIR, RTEB(Code), BM25 and potion baselines) · C 2 (MIT) · D 2 (CPU-size static model) · E 2 (card shows `SentenceTransformer` loading)

## Ready-to-use slot
`embedding_models: huggingface:minishlab/blink-code-16M`
