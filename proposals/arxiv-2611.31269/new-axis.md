# New-axis proposal — arXiv:2611.31269 (judge-reliability protocol)

**Paper:** "Reliability of Language-Model Judges for Quantitative Scientific Question Answering: Evidence from Perovskite Photovoltaics" (arXiv:2611.31269) — vault note [[arxiv-2611.31269]], screened 2026-11-27, score 7/10.

## What the paper shows
On a quantitative perovskite benchmark with deterministically computed ground truth (755 answers from 45,441 records), LLM judges agree near-perfectly with gold only when given the reference key; without it, agreement collapses and rankings invert. Quotes (Abstract): "Withholding the reference causes evaluation fidelity to collapse: frontier agreement drops to κ = 0.557 ± 0.022, and providing retrieved literature passages yields virtually no improvement (κ = 0.576 ± 0.024)." "Without reference keys, local judges degrade to near-random agreement (κ = 0.087 and 0.112), inverting the leaderboard to rank a hallucinating closed-book baseline first (τ ≤ 0.20)."

## Why not expressible in RAG-NIMBF today
The actionable half is already supported: deterministic reference answers + exact-match-style custom metrics (EM/numeric tolerance) over `dataset_ground_truth_field` — a config-only experiment. What is missing is the meta-evaluation: measuring judge agreement against gold (Cohen's κ per judge, judge-swap sensitivity, leaderboard Kendall τ) to detect inverted rankings. RAGAS metrics report scores but no judge-vs-gold agreement statistics.

## What RAG-NIMBF would need
- A custom metric `judge_agreement`: κ between the eval-critic judge's verdict and the deterministic gold label, per RAGAS dimension; plus an experiment flag to run the same config twice with different judge models (`eval_critic_llm` is already an axis) and report ranking agreement (Kendall τ) across judge choices.

## Estimated effort
Small-medium (~3–4 days): one metric class computing κ/τ from existing judge outputs + a report section. Strong guardrail for any future RAGAS-based experiment in the framework.
