# New-axis proposal — arXiv:2611.31266 (multi-run evaluation)

**Paper:** "Agentic Systems Need Multi-Run Evaluation: A Study of Retrieval and Response Variability in a Deployed Enterprise RAG System" (arXiv:2611.31266) — vault note [[arxiv-2611.31266]], screened 2026-11-27, score 7/10.

## What the paper shows
739 questions × 10 runs through a deployed agentic RAG system; single-run evaluation hides reliability issues. Quotes (Abstract): "the retrieval hit rate is 69.4% when the correct page is found in at least one run, but 50.9% when it must be found in all ten." "retrieval is the largest source of divergence (43.9%), and the number of parallel searches at the first retrieval step alone accounts for 20.1% of divergent pairs."

## Why not expressible in RAG-NIMBF today
Every experiment cell is executed once per configuration; there is no run-repetition setting and no any-run/every-run aggregation of the existing gold-doc metrics (hit@k, MRR, nDCG). Most relevant for `mcp_execution_mode: agentic` runs, where sampling makes runs diverge.

## What RAG-NIMBF would need
- Config key `benchmark_runs: 1` (repeat count, different seeds/temperatures) plus aggregation `run_aggregation: mean | any_run | every_run` applied to the existing retrieval metrics — mostly driver-loop + reporting, no new components.
- Per-step trace attribution (which step diverged) is a further, larger piece; mean/any/every aggregation alone captures the paper's headline finding.

## Estimated effort
Small (~2–3 days): repeat loop with seed variation + aggregation in the metrics/reporting layer. Cost scales linearly with run count — note in the experiment README.
