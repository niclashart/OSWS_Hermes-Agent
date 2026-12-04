# E2Mem: Learning to Evolve Agentic Memory Efficiently via Reasoning within Semantic Boundaries

arXiv:2612.05645 · Score 7/10 · Axis: New-Techniques (memory construction)

## Core idea
E2Mem replaces fixed-length/turn-level memory units with segments split at lightweight similarity-based semantic boundaries, lets an agent autonomously choose memory structures ("think-then-memorize", no predefined schemas), and trains the whole memory-construction policy with multi-turn GRPO plus dense turn-level rewards (compression efficiency and quality) on top of sparse QA rewards.

## Results (verbatim quotes)
> "Experimental results on the LongMemEval benchmark demonstrate that E2Mem achieves a 2.7× context compression ratio, substantially reducing memory cost while still outperforming strong baselines in accuracy (i.e., 4.1%∼47.0% gains)." (Abstract)
> "Instead of computationally heavy LLM-based parsing, we employ a lightweight similarity heuristic to demarcate boundaries." (Sec. 1)

## Rubric
A 2 · B 2 · C 1 · D 1 · E 1 — semantic-boundary segmentation itself is a chunking-like idea NIMBF could test, but the RL-trained memory agent is a new component; strong LongMemEval evidence; no code mentioned; needs GRPO training loop; new memory-construction component.

## Relevance for RAG-NIMBF
Not expressible today: agentic memory construction and RL-trained policies are outside the config grid. The semantic-boundary segmentation heuristic could be benchmarked as a chunking-strategy variant (`semantic` exists, but the memory-segmentation variant differs). Vault: [[New-Techniques]].

## Status log
- 2026-12-04 screened
