---
id: arxiv-2611.15467
title: "AutoOntic: Automatic Ontology Induction from Text for Knowledge Graph Construction"
authors: [Alla Chepurova, Aydar Bulatov, Yuri Kuratov, Mikhail Burtsev]
year: 2026
score: 8
rubric: {A: 2, B: 2, C: 1, D: 2, E: 1}
axis: [New-Techniques]
status: fit
gap: graph-retrieval
screened: 2026-11-13
source: https://arxiv.org/abs/2611.15467
pdf: https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2611.15467/paper.pdf
summary: https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2611.15467/summary.md
tags: [rag-radar, New-Techniques]
---
# AutoOntic: Automatic Ontology Induction from Text for Knowledge Graph Construction

**Axis:** [[New-Techniques]] · **Score:** 8/10 · [arxiv.org](https://arxiv.org/abs/2611.15467) · [GitHub](https://github.com/screemix/AutoOntic)

## Core idea
Automatically induces an ontology (type hierarchy, domain/range constraints) for graph-RAG from schema-free LLM extractions; 88% retrieval accuracy on MINE.

## Results
> "On MINE, knowledge graphs organized using an ontology built by AutoOntic achieve 88% retrieval accuracy." (Abstract)

## Rubric
{A: 2, B: 2, C: 1, D: 2, E: 1} — see papers/arxiv-2611.15467/summary.md

## Relevance for RAG-NIMBF
See summary.md.

## Status log
- 2026-11-13 screened
- 2026-11-16 fit: not expressible -> proposals/arxiv-2611.15467/new-axis.md
- 2026-11-16 impl-check: NIMBF missing (graph RAG = new axis, too large), Blueprint not-applicable -> existence check only
- 2026-12-15 gap → [[graph-retrieval]]
