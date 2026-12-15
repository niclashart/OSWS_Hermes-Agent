# New-axis proposal — arXiv:2612.01200

**Paper:** "EGBO: Execution-Grounded Blueprint Optimization via Reinforcement Learning for RAG" — vault note [[arxiv-2612.01200]], screened 2026-12-05, score 7/10.

## What the paper shows
Holds retrieved evidence and the frozen reasoner fixed; RL (GRPO) optimizes only a compact planner emitting structured reasoning blueprints, with cached execution utilities as proxy reward. Quote (Abstract): "EGBO achieves the strongest aggregate performance among the evaluated RAG pipelines and improves macro-average EM and F1 over the strictly matched Base-GRPO control under both reasoners."

## Why not expressible in RAG-NIMBF today
No planner/blueprint stage between retrieval and generation; prompt templates are static text, not learned structured plans with execution utilities.

## What RAG-NIMBF would need
- Config key `query_planner: <none | learned_blueprint>` with a planner checkpoint slot; caching layer for execution utilities; evaluation of planner output quality (EM/F1 already exist).

## Estimated effort
Medium (~1 week) to serve a released planner checkpoint; training is out of scope.
