# From general benchmarks to domain-specific retrieval: evaluating Bilge-embedding-1B and competing models on Turkish financial legislation

Source: https://arxiv.org/abs/2612.25729 (v1, 2026-12-16, arXiv license).

## Core idea
TR-FinReg, a retrieval benchmark for Turkish financial legislation: 1,305 generated questions over 5,795 articles from 173 legal instruments. Tests whether general-benchmark embedding rankings transfer to this domain; also studies indexing unit (article vs fixed 64–512-word windows vs whole document) and reranking effects.

## Key results (verbatim)
- "Qwen3-Embedding-8B scored 87.6 on article-level nDCG@10 (0–100), BM25 scored 82.7 and Bilge-embedding-1B scored 77.2" (Abstract)
- "Qwen led Bilge by 10.4 points (95% instrument-clustered interval 8.6 to 12.2), reversing their order on a developer-reported general benchmark" (Abstract)
- "MaxP improves document Recall@1 for all ten embedding models... Qwen3-8B rises from 64.0 to 86.1" (Sec. 4.4)
- "Reranking narrowed the range of first-stage scores from 12.5 to 4.9 points on 500 questions" (Abstract)

## Rubric
A 2 · B 2 · C 1 · D 2 · E 2 — new Datasets/Evaluation axis contribution: a domain-specific retrieval benchmark usable via `hf-generic`/`csv` adapters; strong protocol (10 embeddings + BM25, clustered CIs, pilot gate, 6 indexing configurations). C=1: dataset described, but release link for TR-FinReg itself not confirmed in the abstract. Feasible (embedding models all ≤ 8B, many smaller); directly maps to `dataset.name` + chunking axes.

## Affected axis
Datasets — candidate dataset adapter; also evidence for chunk-size / indexing-unit comparisons (`chunking_strategies`, `chunk_sizes`).

## Relevance for RAG-NIMBF
Benchmark itself is expressible via `hf-generic`/`csv` dataset adapters once the data is downloadable; the paper's indexing-unit findings (window vs article vs document) map onto existing chunking axes and could motivate a proposal comparing chunking strategies under a 1024-word budget.
