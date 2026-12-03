# D-ACR: Dialogue-Aware Context Retrieval for Long-Term Conversational Memory (arXiv 2612.01976)

## Core idea
Retrieves relevant segments from dialogue history at query time instead of offline-constructed units: KadaneDial, an adaptation of Kadane's maximum-subarray algorithm, dynamically identifies contiguous relevant utterance spans.

## Key results
> "Across four conversational memory benchmarks and four backbone LLMs, D-ACR achieves the highest retrieval hit and recall while retrieving fewer turns than other strong methods, and maintains stable performance regardless of the backbone LLM." (Abstract)

## Rubric score: 7/10
A 2 — query-time dynamic segmentation over sequential discourse, new technique. B 2 — four benchmarks, four backbones. C 1 — code availability unclear. D 2 — encoder-based scoring, feasible. E 1 — conversational-memory segmentation is not a NIMBF axis (no dialogue dataset adapter either).

## Affected axis
New-Techniques (query-time context segmentation); Datasets (conversational memory benchmarks).

## Relevance for RAG-NIMBF
Not expressible: needs a dialogue-history source, query-time segmentation component, and LongMemEval-style dataset adapters.
