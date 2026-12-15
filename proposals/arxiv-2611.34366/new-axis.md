# New-axis proposal — arXiv:2611.34366

**Paper:** "ConTra: A Training Framework for Effective Contextual Retrieval via Prefix Generation" (arXiv:2611.34366) — vault note [[arxiv-2611.34366]], screened 2026-11-26, score 7/10.

## What the paper shows
An RL-trained 2B prefix generator writes one contextual prefix per chunk at indexing time; the prefixes serve both vector search and reranking. New RealContextBench (5 collections, 3 distractor conditions). Quote (Abstract): "ConTra-2B outperforms the prompted 9B baseline using Anthropic's method and the PPLX-4B contextual encoder, with a margin of up to 3.15 points over their best overall scores, while indexing short documents 7.74 times and 2.15 times as fast as those baselines, respectively."

## Why not expressible in RAG-NIMBF today
Contextual chunk prefixes are an ingestion-pipeline step (LLM call per chunk before embedding), not a `chunking_strategy`. The `provider` chunking strategy and `ingestion_method`/`ingestion_options_json` exist only for managed systems; the internal adapter has no LLM-at-ingestion hook. Open code/models (GitHub SStan1/ConTra), 2B generator consumer-GPU feasible.

## What RAG-NIMBF would need
- An ingestion hook for the internal adapter: `ingestion_contextualizer: none | contextual_prefix`, with a generator model + prompt config; prefixes stored alongside chunks and used for embedding (and optionally reranking).
- Evaluation against the non-contextual baseline on the same corpus: a two-value single-axis experiment once the hook exists.

## Estimated effort
Medium (~1 week): ingestion hook + prefix storage; needs an offline caching mode so repeated benchmark runs do not re-pay the indexing LLM cost.
