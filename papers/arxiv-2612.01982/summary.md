# Evaluating Sparse, Dense, and Hybrid Retrieval-Augmented Generation for Sinhala Question Answering (arXiv 2612.01982)

## Core idea
Systematic comparison of BM25 (sparse), BGE-M3 (dense), and hybrid retrieval for Sinhala QA over SQAD, SiQuAD, SinhalaMMLU, with no-retrieval and oracle conditions, three generators, and bootstrap significance testing.

## Key results
> "On SQAD and SiQuAD, BGE-M3 substantially outperformed BM25, while hybrid retrieval achieved the strongest overall retrieval performance." (Abstract)

> "Paired bootstrap analysis found that 87 of 126 generation-level comparisons were statistically significant, with hybrid retrieval outperforming the no-retrieval baseline in all 27 comparisons." (Abstract)

> "Oracle retrieval significantly outperformed hybrid retrieval in 16 of 18 comparisons where available, indicating that retrieval errors remain an important limitation." (Abstract)

## Rubric score: 7/10
A 2 — sparse/dense/hybrid comparison hits the Retrieval axis. B 2 — three datasets, significance tests, oracle bounds. C 1 — code release not confirmed. D 2 — BGE-M3 runs via HF/Ollama. E 2 — dense vs hybrid is largely expressible; caveat: the internal NIMBF adapter has no BM25+dense fusion (managed adapters only), so "hybrid" is only reachable via managed systems today.

## Affected axis
Retrieval (`retrieval_strategy`, `retrieval_top_k`); Embedding (`embedding_models: huggingface:BAAI/bge-m3`).

## Relevance for RAG-NIMBF
Partially expressible today (`retrieval_strategy: [similarity, mmr]`, bge-m3); a true hybrid fusion in the internal adapter is a known gap ("Not expressible today" list).
