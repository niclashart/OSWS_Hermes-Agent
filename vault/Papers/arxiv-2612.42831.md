---
id: arxiv-2612.42831
title: "The Shape of Robustness: Understanding and Mitigating Corpus Poisoning Through Embedding Geometry"
authors: [Matan Ben-Tov, Yoray Herzberg, Mahmood Sharif]
year: 2026
score: 7
rubric: {A: 2, B: 2, C: 0, D: 2, E: 1}
axis: [New-Techniques]
status: screened
screened: 2026-12-29
source: https://arxiv.org/abs/2612.42831
pdf: https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.42831/paper.pdf
summary: https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.42831/summary.md
tags: [rag-radar, New-Techniques]
---
# The Shape of Robustness

**Axis:** [[New-Techniques]] · **Score:** 7/10 · [arXiv](https://arxiv.org/abs/2612.42831) · [PDF](https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.42831/paper.pdf)

## Core idea
Corpus-poisoning susceptibility of 40 retrievers is linked to embedding geometry. HEART, a contrastive fine-tuning defense, reshapes the space; PoisonTEB is the evaluation suite.

## Results
> "we find HEART cuts attack success by over 70%." (Sec. IX-B, additional black-box attacks)

GDPR case study, adversarial response rate: E5-base 54.3%, with HEART 18.6% (table values, Table II).

## Rubric
A 2 · B 2 · C 0 · D 2 · E 1 — 40 retrievers and named baselines, code not yet released, needs attack component.

## Relevance for RAG-NIMBF
No attack injection or attack-success metric.

## Status log
- 2026-12-29 screened
