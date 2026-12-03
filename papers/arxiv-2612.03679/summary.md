# LEAN: Lightweight Evidence Extraction for Advanced Context Compression through Goal-aligned Training (arXiv 2612.03679)

## Core idea
A lightweight context-compression framework for RAG trained with goal-aligned RL: a reward combining answer quality and compression rate optimizes the triad evidence preservation / compression / latency. Supervised warm-up establishes an evidence-aware policy, document-level inference selects evidence.

## Key results
> "LEAN achieves a CR of 78.25%, only 0.78 percentage points above the oracle and closer to its compression budget than any baseline. At this near-oracle operating point, LEAN attains the highest semantic precision and SemF1 among compressors, reaching 59.48 and 57.68, respectively." (Results)

> "Empirical evaluations across various setups show that LEAN consistently achieves competitive RAG performance with high compression rates and extremely low compression latency compared to major baselines." (Abstract)

## Rubric score: 7/10
A 2 — context compression under a budget, new technique. B 2 — multiple setups, strong baselines, evidence-level analysis. C 2 — code + model on GitHub. D 2 — lightweight model, consumer GPU. E 1 — context compression/selection is not a RAG-NIMBF axis (needs new component).

## Affected axis
New-Techniques (context compression); Retrieval (downstream top-k effect).

## Relevance for RAG-NIMBF
Not expressible today: token-budget context selection between retrieval and generation does not exist as a config key. Would need a new compression component/adapter.
