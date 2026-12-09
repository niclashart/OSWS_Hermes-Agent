# MedNav: Navigating Guideline Graphs for Evidence-Grounded Surgical Procedure Coding

**Score: 8/10** · [arXiv](https://arxiv.org/abs/2612.11687) · screened 2026-12-09

## Core idea
Compiles clinical coding guidelines into an executable knowledge graph; an LLM agent may only navigate the graph via tools and must quote the note for every fact; a deterministic executor selects codes and enforces billing rules, turning unresolved facts into targeted questions. Open source, evaluated on 1,965 real operative notes with four open-weight models.

## Key results (verbatim quotes)
> "MedNav improves micro-F1 over retrieval augmentation by 3.9 to 25.0 points, reaching 74.6, with no NCCI, add-on, or unit-limit violations" (Abstract)
> "the LLM acts as an agent that can only navigate the graph through tools, quoting the note for each fact it records; a deterministic executor selects the codes, enforces every encoded rule" (Abstract)

## Rubric
A 2 · B 2 · C 2 · D 1 · E 1 — A2 graph-grounded agentic retrieval with deterministic decision execution is a clear new RAG technique; B2 1,965 real held-out notes, four open-weight models, bootstrap CIs, RAG baseline on same guideline content; C2 open source (amir-aghdam.github.io/MedNav); D1 120B models need an H100, 32B class quantized feasible; E1 KG navigation with quoted evidence is not expressible in RAG-NIMBF.

## Affected axis
New-Techniques

## Relevance for RAG-NIMBF
Graph RAG / knowledge-graph retrieval is explicitly not expressible → New-Techniques. What RAG-NIMBF would need: a graph adapter (executable KG + tool-navigation agent) analogous to the MCP agentic mode, plus an evidence-quoting constraint and rule-violation metric.
