# Yuanbao-Reranker v1.5: Joint Pruning of FFN Width, Attention Heads, and Layer (arXiv 2612.01429)

## Core idea
Structural pruning of decoder-based rerankers along FFN width, GQA head groups, and layer suffix, with ranking-aware recovery training; released checkpoints stay dense and keep the native scoring interface.

## Key results
> "Across ten joint targets from six source checkpoints spanning Qwen3, Qwen2, and Gemma, parameters decrease by 31.16–41.07% and analytical decoder FLOPs at 2,048 tokens by 39.35–49.25%, with Avg. decreases no greater than 2.06 points relative to the published baselines." (Abstract)

> "The 2.370B target achieves a 1.49× median end-to-end speedup on 100-candidate FiQA2018 queries at candidate batch size 1 under eager PyTorch." (Abstract)

## Rubric score: 7/10
A 2 — pruned rerankers as cheaper Reranking-axis options. B 2 — ten targets, six checkpoints, nDCG panels + latency. C 1 — tencent-yuanbao-reranker license (other, not OSI). D 2 — 0.4B/2.4B run well under 24 GB. E 1 — decoder-based listwise scoring, not a sentence-transformers `CrossEncoder`; needs a new provider.

## Affected axis
Reranking (new model family, new provider).

## Relevance for RAG-NIMBF
Not pluggable via `reranker_models` today (CrossEncoder-only). HF cards: tencent/Tencent-Yuanbao-Reranker-v1.5-0.4B and -2B, screened separately.
