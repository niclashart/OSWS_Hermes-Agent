---
gap: evaluation-run-protocols
title: "Evaluation run protocols: multi-run, judge reliability, dialogue simulation, diagnostics"
axis: Evaluation
status: open
papers: 8
effort: M
first_seen: 2026-11-04
updated: 2026-12-28
tags: [rag-radar, gap, Evaluation]
---
# Gap: Evaluation run protocols: multi-run, judge reliability, dialogue simulation, diagnostics

**Axis:** [[Evaluation]] · **Papers:** 8 · **Effort:** M · **Status:** open

## What RAG-NIMBF would need
- `benchmark_runs: <n>` (seed / temperature variation) with `run_aggregation: mean | any_run | every_run` over existing metrics
- Judge-reliability metric `judge_agreement` (κ judge vs. deterministic gold per RAGAS dimension) and Kendall τ of rankings across `eval_critic_llm` choices
- Dynamic multi-turn evaluation: dataset-adapter type `dynamic-simulation` (simulated-user LLM, per-turn context) with a conversation cache (`eval_simulation_cache_path`)
- Post-run fault localization (`fault_localization: none | llm`, `benchmark/diagnostics.py` over checkpoint logs) and per-step trajectory audit with per-step LLM-judge harm metric for the MCP agentic mode
- Grid forecasting / pruning before execution (`matrix_pruning: none | forecast`) with predicted-vs-measured reporting
- Evidence-ladder audit per dataset: fixed reader with none / dense / strongest / gold evidence (gold-evidence rung is missing) to flag retrieval-saturated benchmarks

## Why not expressible today
RAG-NIMBF executes each configuration once over a static question set and reports single-run means; there is no repeat/aggregation key, no judge-agreement metric, no simulated multi-turn adapter and no diagnostic layer that attributes a score drop to a stage.

## Evidence
| paper | screened | score | key result (verbatim quote, section) |
|---|---|---|---|
| [[arxiv-2611.02387]] | 2026-11-04 | 8 | "EviCast correctly decides all 14 HotpotQA retrieval configurations with a forecast error of 2.75 F1 points while reducing diagnostic generation calls by 80%." (Abstract) |
| [[arxiv-2611.03725]] | 2026-11-07 | 9 | "RAGLog achieves a pooled F1 score of 0.73 on runs with naturally occurring faults, outperforming Claude Code (0.58) and Codex (0.52) … It analyzes runs in approximately five seconds at US$0.005 each." (Abstract) |
| [[arxiv-2611.22612]] | 2026-11-20 | 7 | "55.2% of hospital trajectories reaching an acceptable final diagnosis passed through a decision with moderate or severe potential harm and 24.8% through a clinically unacceptable one; the harm rates were 76.2% on MIMIC-IV and 39.6% on ASCENT." (Abstract) |
| [[arxiv-2611.30335]] | 2026-11-25 | 8 | "the Conversation Cacher substantially reduces token consumption, demonstrating its potential to make dynamic evaluation more cost-efficient." (Abstract) |
| [[arxiv-2611.31266]] | 2026-11-27 | 7 | "the retrieval hit rate is 69.4% when the correct page is found in at least one run, but 50.9% when it must be found in all ten." (Abstract) |
| [[arxiv-2611.31269]] | 2026-11-27 | 7 | "Withholding the reference causes evaluation fidelity to collapse: frontier agreement drops to κ = 0.557 ± 0.022, and providing retrieved literature passages yields virtually no improvement (κ = 0.576 ± 0.024)." (Abstract) |
| [[arxiv-2612.19492]] | 2026-12-16 | 8 | "the RAGLynx evaluator achieves 90.7% correctness compared to 66.3% for RAGChecker and 46.0% for RAGAS, with the largest gains on multiple-choice and unanswerable queries (Abstract)" |
| [[arxiv-2612.35738]] | 2026-12-24 | 7 | "On three benchmarks, the strongest pipeline improves on dense retrieval by at most 3.5 F1 for two reader families" (Abstract) |

## Effort & dependencies
Medium overall; the pieces are independent: multi-run ~2–3 days (S), judge agreement ~3–4 days, fault localization ~3–5 days, simulation adapter ~1 week, forecaster ~1 week (value grows with grid size), trajectory audit L. Multi-run is the highest value-per-effort item (2026-11 gap report).

## Status log
- 2026-12-15 migrated from proposals/*/new-axis.md (6 papers)
- 2026-12-21 added [[arxiv-2612.19492]]
- 2026-12-28 +1: [[arxiv-2612.35738]]
