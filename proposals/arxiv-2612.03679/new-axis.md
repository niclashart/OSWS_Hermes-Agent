# New-axis proposal — arXiv:2612.03679

**Paper:** "LEAN: Lightweight Evidence Extraction for Advanced Context Compression through Goal-aligned Training" — vault note [[arxiv-2612.03679]], screened 2026-12-03, score 7/10.

## What the paper shows
Extractive context compression trained with goal-aligned RL (answer quality + compression rate reward). Quote (Results): "LEAN achieves a CR of 78.25%, only 0.78 percentage points above the oracle ... reaching [semantic precision] 59.48 and SemF1 57.68"; lower compression latency than major baselines.

## Why not expressible in RAG-NIMBF today
Context compression / selection under a token budget is a listed gap; there is no compression-stage component or compression-rate metric.

## What RAG-NIMBF would need
- New stage `context_compression: <none | lean:<model>>` between retrieval and prompt assembly; metrics `compression_rate`, `sem_f1` (BERTScore-family infrastructure exists); token-budget axis.

## Estimated effort
Medium (~4–6 days) if the released compressor loads on consumer GPU; otherwise blocked on checkpoint availability/license.
