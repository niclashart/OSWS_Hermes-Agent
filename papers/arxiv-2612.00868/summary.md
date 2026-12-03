# Instinct-Reranker: From Ranking to Decisions in Retrieval (arXiv 2612.00868)

## Core idea
Pointwise rerankers (0.8B/2B/4B) trained so the score level is stable across retrains, making P(yes) usable both as a ranking score and as a decision threshold (keep/discard, answer triggering, budget constraints) in a single forward pass.

## Key results
> "As rankers, our models match or outperform open rerankers of their size on most of nine benchmark families." (Abstract)

> "As decision models, our 4B model outperforms open rerankers and matches or outperforms frontier decision models on tasks such as answer triggering, budget constraints, and decisions across broad retrieval tasks, while ranking at least as well." (Abstract)

## Rubric score: 7/10
A 2 — rerankers usable as decision gates (Reranking axis + adaptive context selection). B 2 — nine benchmark families, open + frontier baselines. C 2 — all three models on Hugging Face. D 2 — 0.8B–4B, consumer GPU. E 1 — P(yes) pointwise scoring is not the sentence-transformers `CrossEncoder` interface; needs provider work (task-instruction prompts).

## Affected axis
Reranking; New-Techniques (score-threshold context gating).

## Relevance for RAG-NIMBF
Models are on HF but load via transformers text-generation, not `CrossEncoder` — not directly pluggable into `reranker_models` today; decision-threshold truncation would be a new config key.
