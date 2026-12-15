---
id: arxiv-2612.02208
title: "GovernRAG: Governance of Retrieval and Response Generation"
authors: [GovernRAG team]
year: 2026
score: 8
rubric: {A: 2, B: 2, C: 1, D: 2, E: 1}
axis: [New-Techniques, Prompting]
status: fit
gap: evidence-sufficiency-gate
screened: 2026-12-03
source: https://arxiv.org/abs/2612.02208
pdf: https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.02208/paper.pdf
summary: https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.02208/summary.md
tags: [rag-radar, New-Techniques]
---
# GovernRAG

**Axis:** [[New-Techniques]] · **Score:** 8/10 · [arXiv](https://arxiv.org/abs/2612.02208) · [PDF](https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.02208/paper.pdf)

## Core idea
Deployment governance for RAG: immutable Knowledge-Scope Contract (approved document/chunk snapshot, blocks inference on mismatch) plus Grounding Contract (evidence sufficiency, claim checks, one repair, else abstain).

## Results
> "Each unrestricted configuration (dense and hybrid) returned 9 out-of-scope chunks among 50 retrieved results and crossed the approved boundary in 6 of 10 live queries. No out-of-scope chunks were observed for human-scoped retrieval or GovernRAG." (Evaluation)

> "The heuristic verifier abstained on 4 of 8 answerable queries, reducing task success to 50.0%." (Evaluation)

## Rubric
A 2 · B 2 · C 1 · D 2 · E 1 — scope restriction + grounding gate need new components.

## Relevance for RAG-NIMBF
Abstention partially via `abstain_strict`; scope contract / grounding verifier are new-axis material.

## Status log
- 2026-12-03 screened
- 2026-12-07 fit-check: fit
- 2026-12-09 impl-check: NIMBF missing, Blueprint partial
- 2026-12-15 gap → [[evidence-sufficiency-gate]]
