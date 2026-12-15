# New-axis proposal — arXiv:2611.39979

**Paper:** "Adaptive Temporal Retrieval for Time-Sensitive Question Answering (TempoRAG)" — vault note [[2611.39979]], screened 2026-12-01, score 8/10.

## What the paper shows
A temporal policy on top of one dense index: two-head query router (retrieval necessity; current/historical/timeless), a date window following the question's time cue, a sufficiency loop, and date-aware sentence selection. Quote (Abstract): "beats it [standard RAG] on 193 questions about six held-out entities (0.762 vs. 0.684, p=6.1e-5)"; "Ablations attribute most of the gains to the entity cut and the sentence selector."

## Why not expressible in RAG-NIMBF today
No temporal metadata handling: no date filters, no time-cue routing, no date-aware selection. Retrieval axes are purely similarity/MMR/multi-hop.

## What RAG-NIMBF would need
- Chunk metadata `date` field in dataset adapters; config keys `temporal_routing: <bool>`, `temporal_window: <auto | fixed-span>`, `date_aware_selection: <bool>`; a time-sensitive QA dataset adapter (TimeQA-like).

## Estimated effort
Medium (~1 week): metadata plumbing + router stage; sentence selection reuses the LLM provider.
