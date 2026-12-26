# What Matters Under a Token Budget? An Empirical Study of Conversational Memory Retrieval

https://arxiv.org/abs/2612.40094

## Core idea
Empirical study of conversational memory retrieval under 512–8192 token history budgets: candidate pool size, cross-encoder reranking (zero-shot vs fine-tuned) and memory representation.

## Results (quotes)
> "cross-encoder reranking of a hybrid top-50 candidate pool improves answer accuracy over selection from the full hybrid ranking by 22.6 percentage points (pp) on LongMemEval ($n=84$) and 11.0 pp on LoCoMo ($n=200$)" (Abstract)

> "post hoc expansion to top-100 improves accuracy from 60.0% to 66.0% and budget utilization from 76.7% to 99.8%." (Abstract)

> "The fine-tuned system has no observed accuracy advantage over zero-shot in any of the four conditions." (Abstract)

## Rubric: 7/10
- A 1: study of existing reranking and candidate-pool options
- B 2: two datasets with hybrid and Mem0 comparisons
- C 0: no code linked
- D 2: small MiniLM encoders
- E 2: reranker and candidate pool are config values

## Affected axis
Reranking. Partly expressible: `retrieval_strategy: hybrid`, `retrieval_fetch_k`, `reranker_model: huggingface:cross-encoder/ms-marco-MiniLM-L-6-v2`. Token-budget selection (gap `context-compression-selection`) and LongMemEval/LoCoMo are not covered.
