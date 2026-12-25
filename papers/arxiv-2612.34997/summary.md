# Looking Is Not Using: Training-Free LLM Reranking via OV-Circuit Attribution

https://arxiv.org/abs/2612.34997

## Core idea
OVHead is a training-free reranker. A frozen LLM writes a brief answer, an answer direction is derived from hidden states with vs. without the passages, and each passage is scored by the positive OV-circuit projections of selected attention heads.

## Key results
> "OVHead achieves the highest average NDCG@10 on all three backbones, reaching 49.33 on SmolLM3-3B, 53.44 on Qwen3-4B-Instruct, and 53.30 on Llama-3.1-8B-Instruct." (Sec. 4.2)

> "OVHead relies on white-box access to hidden states and at least partially relevant generated answers" (Sec. Conclusion)

## Rubric: 9/10
- A 2: touches Reranking with a new LLM-based method
- B 2: BEIR and BRIGHT-Pro, named training-free and supervised baselines
- C 2: code at github.com/yixuantt/OVHead, MIT
- D 2: 3B–8B open-weight models
- E 1: needs a new white-box (transformers) reranker provider

## Affected axis
Reranking. Not expressible: `reranker_model` only takes `huggingface:` cross-encoders (gap `llm-reranker-cascade`).
