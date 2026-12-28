---
id: arxiv-2612.32455
title: "MANTA: Information-Adaptive Context Compression via Matryoshka Tokens and Tolerance-Conditioned Allocation"
authors: [Jianhan Liao, Fanhu Zeng, Yu Bao, Yikang Li]
year: 2026
score: 8
rubric: {A: 2, B: 2, C: 2, D: 2, E: 0}
axis: [New-Techniques]
status: fit
gap: context-compression-selection
screened: 2026-12-25
source: https://arxiv.org/abs/2612.32455
pdf: https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.32455/paper.pdf
summary: https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.32455/summary.md
tags: [rag-radar, New-Techniques]
---
# MANTA: Information-Adaptive Context Compression via Matryoshka Tokens and Tolerance-Conditioned Allocation

**Axis:** [[New-Techniques]] · **Score:** 8/10 · [arXiv](https://arxiv.org/abs/2612.32455) · [PDF](https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.32455/paper.pdf)

## Core idea
MANTA compresses each context chunk into nested Matryoshka tokens. A lightweight allocator, conditioned on a loss tolerance, decides how many tokens each chunk keeps, so dense contexts get more budget than redundant ones.

## Results
> "MANTA consistently outperforms existing context compression methods across different compression ratios, improving average token-F1 by 9.3% relative in domain and 5.4% out of domain over the strongest compression-matched baseline." (Sec. Abstract)

## Rubric
A 2 · B 2 · C 2 · D 2 · E 0 — new compression technique; six in-domain and six out-of-domain MRQA datasets vs compression baselines; github.com/SII-ljh/MANTA, Apache-2.0; 1B–8B backbones; soft tokens must be injected into the generator; not possible via Ollama/OpenAI API.

## Relevance for RAG-NIMBF
Not expressible: no context-compression component (gap `context-compression-selection`).

## Status log
- 2026-12-25 screened
- 2026-12-28 fit → [[context-compression-selection]]
