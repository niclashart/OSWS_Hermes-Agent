# New-axis proposal — arXiv:2612.05645

**Paper:** "E2Mem: Learning to Evolve Agentic Memory Efficiently via Reasoning within Semantic Boundaries" — vault note [[2612.05645]], screened 2026-12-04, score 7/10.

## What the paper shows
Memory units split at lightweight similarity-based semantic boundaries; an agent autonomously chooses memory structures ("think-then-memorize"); the memory-construction policy is trained with multi-turn GRPO plus dense turn-level rewards. Quote (Abstract): "E2Mem achieves a 2.7× context compression ratio, substantially reducing memory cost while still outperforming strong baselines in accuracy (i.e., 4.1%∼47.0% gains)."

## Why not expressible in RAG-NIMBF today
No offline/online memory-construction stage exists; semantic-boundary splitting at memory granularity is distinct from the `semantic` chunking axis (which segments raw docs, not dialogue memory).

## What RAG-NIMBF would need
- New stage `memory_construction: <none | semantic_boundaries | agentic>` between dataset ingestion and retrieval; conversational-memory dataset adapter (LongMemEval).

## Estimated effort
Medium (~1 week for the heuristic variant; the RL-trained policy is out of scope for benchmarking — benchmark the released behaviour only).
