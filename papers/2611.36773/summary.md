# 2611.36773 — ShieldRAG: Defense Against Complex Corpus-Poisoning Attacks

**Link:** https://arxiv.org/abs/2611.36773 · 2026-11-27 · PDF in `papers/2611.36773/paper.pdf`

## Core idea
Multi-stage defense pipeline against corpus poisoning: filter pseudo-relevant docs, generate a candidate answer per retained document, build candidate-specific queries for multi-perspective re-retrieval, then LLM-filter conflicting/unsupported content into verification evidence for the final response. Also introduces a mixed-poisoning evaluation framework (retrieval- + generation-oriented attacks).

## Key results (verbatim)
> "Extensive experiments demonstrate that ShieldRAG achieves competitive robustness against both single-method poisoning attacks and complex mixed poisoning involving multiple attack methods." (Abstract)

## Rubric (7/10)
- A 2 — corrective/verification defense loop over retrieval (self-reflective RAG family, not expressible).
- B 1 — "competitive robustness" claims; mixed-poisoning framework is novel but baselines/detail limited in abstract/HTML.
- C 1 — no code release stated.
- D 2 — single LLM loop, feasible on consumer GPU.
- E 1 — multi-stage defense loop needs a new component (NIMBF has no corrective-RAG axis).

## Affected axis
New-Techniques (poisoning-defense retrieval loop / verification evidence construction).

## Source data (retrieved 2026-12-01)
Abstract + arxiv.org/html/2611.36773.
