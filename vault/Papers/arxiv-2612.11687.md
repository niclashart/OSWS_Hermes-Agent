---
id: arxiv-2612.11687
title: "MedNav: Navigating Guideline Graphs for Evidence-Grounded Surgical Procedure Coding"
authors: [see arXiv]
year: 2026
score: 8
rubric: {A: 2, B: 2, C: 2, D: 1, E: 1}
axis: [New-Techniques]
status: fit
gap: graph-retrieval
screened: 2026-12-09
source: https://arxiv.org/abs/2612.11687
pdf: https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.11687/paper.pdf
summary: https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.11687/summary.md
tags: [rag-radar, New-Techniques]
---
# MedNav: Navigating Guideline Graphs for Evidence-Grounded Surgical Procedure Coding

**Axis:** [[New-Techniques]] · **Score:** 8/10 · [arXiv](https://arxiv.org/abs/2612.11687) · [PDF](https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.11687/paper.pdf)

## Core idea
Compiles clinical coding guidelines into an executable knowledge graph; an LLM agent may only navigate the graph via tools and must quote the note for every fact; a deterministic executor selects codes and enforces billing rules, turning unresolved facts into targeted questions. Open source, evaluated on 1,965 real operative notes with four open-weight models.

## Results
> "MedNav improves micro-F1 over retrieval augmentation by 3.9 to 25.0 points, reaching 74.6, with no NCCI, add-on, or unit-limit violations" (Abstract)

## Rubric
A 2 · B 2 · C 2 · D 1 · E 1 — A2 graph-grounded agentic retrieval with deterministic decision execution is a clear new RAG technique; B2 1,965 real held-out notes, four open-weight models, bootstrap CIs, RAG baseline on same guideline content; C2 open source (amir-aghdam.github.io/MedNav); D1 120B models need an H100, 32B class quantized feasible; E1 KG navigation with quoted evidence is not expressible in RAG-NIMBF.

## Relevance for RAG-NIMBF
Graph RAG / knowledge-graph retrieval is explicitly not expressible → New-Techniques. What RAG-NIMBF would need: a graph adapter (executable KG + tool-navigation agent) analogous to the MCP agentic mode, plus an evidence-quoting constraint and rule-violation metric.

## Status log
- 2026-12-09 screened
- 2026-12-15 gap → [[graph-retrieval]]
