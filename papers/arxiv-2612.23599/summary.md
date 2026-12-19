id: arxiv-2612.23599
title: "DocsQA: A Benchmark for Documentation Retrieval and Answer Coverage in Developer Support"
score: 8
date: 2026-12-19
source: https://arxiv.org/abs/2612.23599
---

# DocsQA (arXiv 2612.23599) — Score 8/10

## Core idea
Benchmark for developer-support RAG: 467 real GitHub-Discussions questions over 4,860 fixed documentation pages (GitHub Docs, Prisma, Supabase, Tailwind CSS), 601 normalized question-page labels, 1,926 model-generated weighted answer requirements. Evaluates page recovery (Recall@10), weighted aspect coverage (WAC) of answers, and runtime token usage separately, for 5 static retrievers and 3 agent configurations.

## Key results (verbatim quotes)
- "Hybrid uses 13,192 tokens per question against Filesystem's 33,394, a 60.5% reduction. ... WAC spans 71.07–72.19%. Hybrid minus Filesystem is −0.42 pp (95% interval [−2.44,+1.62]). Both intervals include zero." (Sec. 4.2)
- "Dense exceeds BM25 by 16.34 percentage points (pp) in Recall@10. Hybrid gains 1.73 pp with native links and loses 10.74 pp with reranking." (Sec. 4.2)
- "An agent can therefore score well on coverage while citing few of the labeled pages." (Sec. 4.2)
- "Across three reviews of the same 50 documentation packages, 111 of 150 judgments (74.0%) rated the supplied pages sufficient to answer the question." (Abstract)

## Rubric score: 8/10
- A 2 — new real-world RAG benchmark + new answer-coverage metric (WAC) → Datasets/Evaluation axes.
- B 2 — 4,670 static rankings, 1,401 agent episodes, paired bootstrap 95% intervals, ablations.
- C 2 — public data repo (docsqa-data, pinned manifest hashes) + experiment record; open.
- D 2 — evaluation only; no heavy training.
- E 1 — needs a new dataset adapter + a custom metric (WAC); not expressible as a current `dataset.name` value.

## Affected axis
Datasets (per nimbf-capabilities.md); new metric WAC touches Evaluation.

## Fit-check hook
Candidate for a `dataset` adapter proposal (jsonl-shared corpus + question-page labels) — but WAC metric and answer-requirement scoring are not expressible in RAG-NIMBF today.
