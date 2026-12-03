# Conflict-Aware Retrieval-Augmented Generation: Knowledge Conflict Detection, Reranking, and Adaptive Context Selection (arXiv 2611.41367)

## Core idea
Adds LLM-as-a-judge conflict detection at two pipeline stages — ingestion (compare new chunk vs similar existing chunks, user resolves before admission) and retrieval (surface conflicts among top chunks) — plus pointwise/listwise reranking and a score-cliff rule that sets context length from cross-encoder score drops.

## Key results
> "the ingestion-time judge reaches an F1 of 81.2% on FEVER and 95.0% on SICK sentence pairs." (Abstract)

> "both rerankers raise nDCG@10 from 49.1 to 70.6 and are statistically indistinguishable" under the TREC-DL protocol with BM25 over full MS MARCO. (Abstract)

> "the ingestion check cuts contaminated contexts from 85% to 18% of the affected questions, the list-wise reranker outperforms the cross-encoder by 11.6 points of answer accuracy, and the truncation gain does not carry over to answers." (Abstract)

## Rubric score: 8/10
A 2 — conflict detection at two stages + adaptive context-length rule, multiple new techniques. B 2 — FEVER/SICK/MS MARCO/Wikipedia, end-to-end answer-accuracy analysis. C 1 — code availability not confirmed. D 2 — cross-encoder + LLM judge, consumer-grade. E 1 — ingestion-time conflict admission and score-cliff truncation are not NIMBF axes; reranking half is expressible.

## Affected axis
New-Techniques (conflict-aware ingestion/admission, score-cliff context selection); Reranking (expressible via `reranker_models`).

## Relevance for RAG-NIMBF
Reranking comparison is expressible today (`reranker_models: [null, huggingface:BAAI/bge-reranker-v2-m3]`). Conflict-detection stages need new components (ingestion-time judge + retrieval-time warning).
