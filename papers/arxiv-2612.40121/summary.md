# GraphRAG Without a Graph Database: Dual-Index Triplet Retrieval on a Standard Search Engine

https://arxiv.org/abs/2612.40121

## Core idea
LLM-extracted (S,R,O) triplets are stored as a second index in the same text-search engine and retrieved by the same BM25 + dense + reranker pipeline, without a graph database or traversal.

## Results (quotes)
> "inlining the identical verbalized triplets into document bodies lowers retrieval below the text-only baseline, while indexing them separately raises recall@10 by +9.1pp on a 762-query gold set." (Abstract)

> "Under the token-matched control the second index gains on four of five corpora and loses on ESCI (-0.69pp)" (Abstract)

> "on HotpotQA there is no end-to-end gain, as retrieval is already near-saturated." (Abstract)

## Rubric: 7/10
- A 2: new option: separate triplet index beside the text index
- B 2: several corpora, compared with text-only baseline and HippoRAG2
- C 0: no code linked
- D 2: Qwen3.5-27B extraction, open weights, quantised/Ollama
- E 1: needs extraction step and second index

## Affected axis
Retrieval. Not expressible: RAG-NIMBF has no LLM triplet ingestion or second index (gaps `graph-retrieval`, `ingestion-llm-enrichment`).
