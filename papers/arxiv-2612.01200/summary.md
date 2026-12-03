# EGBO: Execution-Grounded Blueprint Optimization via Reinforcement Learning for RAG (arXiv 2612.01200)

## Core idea
Holds retrieved evidence and the frozen reasoner fixed and RL-optimizes only a compact planner that emits structured reasoning blueprints; cached execution utilities serve as a proxy reward so no reasoner calls happen inside the policy loop (GRPO).

## Key results
> "Across six QA datasets and two frozen reasoners, EGBO achieves the strongest aggregate performance among the evaluated RAG pipelines and improves macro-average EM and F1 over the strictly matched Base-GRPO control under both reasoners." (Abstract)

> "At ten distractors, automatic reference-alignment diagnostics detect fewer positive distractor references for EGBO than Base-GRPO (0.86 vs. 2.33 per example)" (Abstract)

## Rubric score: 7/10
A 2 — RL-trained structured reasoning plans, agentic/prompting new technique. B 2 — six datasets, two reasoners, controlled GRPO comparison, distractor robustness. C 1 — code release not confirmed in abstract. D 2 — frozen 7B-class reasoners, planner training feasible. E 1 — trained planner produces the prompt structure; not a NIMBF config value.

## Affected axis
New-Techniques (learned reasoning-blueprint planning); Prompting (blueprints ≈ richer prompt templates).

## Relevance for RAG-NIMBF
Not expressible: blueprint planning requires a trained planner component between retrieval and generation.
