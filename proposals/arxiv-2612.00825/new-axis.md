# New-axis proposal — arXiv:2612.00825

**Paper:** "How Does Soft Context Compression Adapt to New Knowledge? Test-Time Refinement on Top of Supervised Training" — vault note [[arxiv-2612.00825]], screened 2026-12-05, score 7/10.

## What the paper shows
Soft context compressors (PISCO, xRAG, ICAE) trail raw-passage readers on new knowledge; test-time refinement (few gradient steps per passage on stored vectors, no labels) recovers much of the gap. Quote (Abstract): "the published PISCO trails its raw-passage reader by 22–28 percentage points ... applying refinement to the published PISCO, xRAG, and ICAE recovers 17–57% of the gap on every new-information test set."

## Why not expressible in RAG-NIMBF today
Context compression under a token budget is a listed gap; soft-compression (compressed vectors instead of text) additionally needs a generator-side interface change, and test-time refinement is a per-passage training step.

## What RAG-NIMBF would need
- `context_compression: <none | soft:<model> | extractive>` axis with compressor adapters; optional `compression_test_time_refinement: <bool>`; staleness-aware evaluation datasets (new events).

## Estimated effort
Large (generator interface change); benchmark compressors only if an open compressor + refinement recipe is reproducible on consumer GPU.
