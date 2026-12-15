# New-axis proposal — arXiv:2611.41367

**Paper:** "Conflict-Aware Retrieval-Augmented Generation: Knowledge Conflict Detection, Reranking, and Adaptive Context Selection" — vault note [[arxiv-2611.41367]], screened 2026-12-05, score 8/10.

## What the paper shows
LLM-judge conflict detection at ingestion (new chunk vs similar existing chunks) and retrieval (conflicts among top chunks), plus reranking and a score-cliff rule for context length. Quote (Abstract): "the ingestion-time judge reaches an F1 of 81.2% on FEVER and 95.0% on SICK sentence pairs"; "both rerankers raise nDCG@10 from 49.1 to 70.6."

## Why not expressible in RAG-NIMBF today
No conflict/consistency stage at ingestion or retrieval; adaptive context length from score cliffs is not expressible (fixed `retrieval_top_k` only).

## What RAG-NIMBF would need
- Config keys `conflict_detection: <none | ingestion | retrieval | both>` with an LLM-judge stage; `adaptive_context_rule: <score_cliff>` making top-k dynamic per query; poisoned/conflicting-corpus dataset option for evaluation.

## Estimated effort
Medium (~1 week): two judge stages + dynamic context assembly; shares the poisoning-corpus need with ShieldRAG.
