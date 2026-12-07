# New-axis proposal — arXiv:2612.01976

**Paper:** "D-ACR: Dialogue-Aware Context Retrieval for Long-Term Conversational Memory" — vault note [[arxiv-2612.01976]], screened 2026-12-06, score 8/10.

## What the paper shows
Query-time retrieval of relevant segments from dialogue history instead of offline-constructed memory units; KadaneDial (maximum-subarray adaptation) finds contiguous relevant utterance spans. Quote (Abstract): "Across four conversational memory benchmarks and four backbone LLMs, D-ACR achieves the highest retrieval hit and recall while retrieving fewer turns than other strong methods."

## Why not expressible in RAG-NIMBF today
No conversational-memory dataset adapter and no contiguous-span retrieval policy (retrieval units are fixed chunks, not dynamic spans over a dialogue).

## What RAG-NIMBF would need
- Dataset adapter for dialogue-history QA (LongMemEval-class); retrieval unit `contiguous_span` with the Kadane-style selector as a lightweight component (no LLM).

## Estimated effort
Medium (~1 week): dataset adapter + span selector; heuristics only, no training.
