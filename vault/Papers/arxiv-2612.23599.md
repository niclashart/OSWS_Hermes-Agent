id: arxiv-2612.23599
title: "DocsQA: A Benchmark for Documentation Retrieval and Answer Coverage in Developer Support"
authors: [PowderXu, et al.]
year: 2026
score: 8
rubric: {A: 2, B: 2, C: 2, D: 2, E: 1}
axis: [Datasets]
status: fit
gap: misc-unclustered
screened: 2026-12-19
source: https://arxiv.org/abs/2612.23599
pdf: https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.23599/paper.pdf
summary: https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.23599/summary.md
tags: [rag-radar, Datasets]
---
# DocsQA: A Benchmark for Documentation Retrieval and Answer Coverage in Developer Support

**Axis:** [[Datasets]] · **Score:** 8/10 · [arXiv](https://arxiv.org/abs/2612.23599) · [PDF](https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/arxiv-2612.23599/paper.pdf)

## Core idea
Benchmark linking 467 real GitHub-Discussions questions to 4,860 documentation pages across four software products (GitHub Docs, Prisma, Supabase, Tailwind CSS), with 601 normalized question-page labels and 1,926 model-generated weighted answer requirements. Evaluates static retrievers and search agents jointly on page recovery (Recall@10), weighted aspect coverage (WAC) of answers, and runtime token usage — showing these three outcomes decouple.

## Results
> "Hybrid uses 13,192 tokens per question against Filesystem's 33,394, a 60.5% reduction. ... WAC spans 71.07–72.19%. Hybrid minus Filesystem is −0.42 pp (95% interval [−2.44,+1.62])." (Sec. 4.2)

> "Dense exceeds BM25 by 16.34 percentage points (pp) in Recall@10. Hybrid gains 1.73 pp with native links and loses 10.74 pp with reranking." (Sec. 4.2)

## Rubric
A 2 · B 2 · C 2 · D 2 · E 1 — A2: real developer-doc RAG benchmark with new answer-coverage metric; B2: 5 retrievers, 3 agents, bootstrap CIs, public data+code (docsqa-data); C2: MIT-style public repo; D2: lightweight evaluation; E1: needs a new dataset adapter (question-page-labels + WAC not expressible as an existing dataset value).

## Relevance for RAG-NIMBF
Datasets axis candidate (`dataset.name` adapter for DocsQA) plus a candidate retrieval metric (weighted aspect coverage). Not loadable today → weekly fit check / gap backlog.

## Status log
- 2026-12-19 screened

- 2026-12-21 fit → [[misc-unclustered]]
