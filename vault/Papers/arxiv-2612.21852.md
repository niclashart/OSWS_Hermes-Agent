---
id: arxiv-2612.21852
title: "Retrieve, Read, or Reason? Dynamic Action Trajectory Optimization for Multimodal Document Understanding"
authors: [ATOM team, SuDIS-ZJU]
year: 2026
score: 8
rubric: {A: 2, B: 2, C: 2, D: 1, E: 1}
axis: [New-Techniques]
status: fit
gap: multimodal-retrieval
screened: 2026-12-16
source: https://arxiv.org/abs/2612.21852
pdf: https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.21852/paper.pdf
summary: https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.21852/summary.md
tags: [rag-radar, New-Techniques]
---
# Retrieve, Read, or Reason? (ATOM)

**Axis:** [[New-Techniques]] · **Score:** 8/10 · [arXiv](https://arxiv.org/abs/2612.21852) · [PDF](https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.21852/paper.pdf)

## Core idea
Training-free agentic framework for multimodal document QA: chooses among Retrieve/Read/Reason actions with a Visual-Semantic Lookahead Planner that simulates trajectories in a latent belief space and prunes low-value continuations. +3.81%/+3.62% average accuracy on GLM/Qwen backbones.

## Results
> "average gains across the tested backbones (+3.81% on GLM and +3.62% on Qwen) indicate broad effectiveness across these backbones" (Abstract)

## Rubric
A 2 · B 2 · C 2 · D 1 · E 1 — code open (CC BY 4.0), needs VLM backbones; agentic trajectory planning beyond current axes.

## Relevance for RAG-NIMBF
New technique: agentic retrieve/read/reason planning with lookahead; gap candidate `agentic-trajectory-planning`.

## Status log
- 2026-12-16 screened

- 2026-12-21 fit → [[multimodal-retrieval]]
