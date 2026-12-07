# New-axis proposal — arXiv:2612.03623

**Paper:** "Web-to-Table: A Comparison of RAG Pipelines for Web-based Table Completion" — vault note [[arxiv-2612.03623]], screened 2026-12-03, score 7/10.

## What the paper shows
Per-cell vs per-entity vs adaptive retrieval (extra LLM-written queries on evidence insufficiency) for filling table cells from the live web; introduces W2T-Bench (1,200 cells). Quote (Abstract): "the adaptive RAG pipeline was the most accurate on every dataset ... It reached 89.9% cell accuracy against 85.1% and 70.4%, while issuing 41% fewer searches and incurring approximately 26% lower cost."

## Why not expressible in RAG-NIMBF today
Two gaps: (1) evidence-insufficiency-triggered re-search is not expressible (multi-hop rounds are fixed-count, not sufficiency-gated); (2) W2T-Bench is a live-web task — no structured-output (table cell) dataset adapter with fill-rate metrics exists.

## What RAG-NIMBF would need
- `retrieval_sufficiency_loop: <bool>` (LLM-judged insufficiency triggers extra queries, budget-capped); a structured-output dataset mode (`dataset_output: table_cells`) with cell-accuracy and fill-rate metrics; W2T-Bench adapter only if a static snapshot is published (live web is not reproducible).

## Estimated effort
Medium–Large; sufficiency loop ~3–4 days, structured-output mode ~1 week.
