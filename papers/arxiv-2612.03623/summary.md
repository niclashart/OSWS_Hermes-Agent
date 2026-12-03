# Web-to-Table: A Comparison of RAG Pipelines for Web-based Table Completion (arXiv 2612.03623)

## Core idea
Compares three retrieval organisations for filling table cells from the live web: per-cell search, per-entity search, and adaptive RAG that issues extra LLM-written queries wherever evidence is insufficient. Introduces W2T-Bench (1,200 cells, products/cities/athletes, multi-hop, reference sources excluded).

## Key results
> "the adaptive RAG pipeline was the most accurate on every dataset across three rounds. It reached 89.9% cell accuracy against 85.1% and 70.4%, while issuing 41% fewer searches and incurring approximately 26% lower cost than the value-wise pipeline." (Abstract)

> "All pipelines achieved approximately 95% precision on filled cells, so they differed mainly in how many cells they could fill." (Abstract)

## Rubric score: 7/10
A 2 — adaptive retrieval triggering + new benchmark (Datasets/Evaluation). B 2 — 1,200 cells, 3 pipelines, 3 rounds, cost analysis. C 2 — evaluation framework public. D 2 — API LLMs, feasible. E 1 — evidence-insufficiency-triggered re-search is not a NIMBF axis.

## Affected axis
New-Techniques (adaptive re-retrieval); Datasets (W2T-Bench).

## Relevance for RAG-NIMBF
Adaptive query triggering is beyond `retrieval_multihop` (fixed rounds, no insufficiency check) — new axis needed. W2T-Bench could be a dataset adapter (web-crawl dependency makes it non-trivial).
