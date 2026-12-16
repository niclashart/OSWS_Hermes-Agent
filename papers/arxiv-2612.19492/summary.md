# Validate the Evaluator Before You Optimize: Scenario-Aware Diagnosis and Intervention for RAG-Based Software Systems (RAGLynx)

arXiv: https://arxiv.org/abs/2612.19492 · Score: 8/10 · 2026-12-11

## Core idea
RAG evaluators are rarely validated themselves. RAGLynx combines scenario-driven benchmarking, a calibrated semantic evaluator, a semantic–lexical diagnostic layer, and an intervention recommender — moving RAG evaluation from passive scoring to diagnosis-guided intervention selection.

## Key results (verbatim quotes)
> "In a controlled meta-evaluation on 300 QA pairs adjudicated by a human-calibrated LLM judge (kappa = 0.88), the RAGLynx evaluator achieves 90.7% correctness compared to 66.3% for RAGChecker and 46.0% for RAGAS, with the largest gains on multiple-choice and unanswerable queries" (Abstract)

> "a frozen optimized pipeline evaluated on held-out SE documents raises answer correctness from 53.3% to 72.0% and reduces confident hallucinations from 12.7% to 5.3%" (Abstract)

> "Blind validation indicates that semantic-lexical divergence primarily reflects response-format and length mismatches rather than hallucination (AUC 0.35 against judge-defined errors), so we treat it as a format-level diagnostic" (Abstract)

## Rubric
A 2 · B 2 · C 1 · D 1 · E 2 — A=2: directly targets the Evaluation axis (evaluator calibration + diagnosis); B=2: meta-evaluation vs RAGAS/RAGChecker, utility study, significance tests; C=1: replication package at anonymous.4open.science (not a permanent license); D=1: relies on LLM-judge APIs; E=2: evaluator-calibration protocol implementable as custom metrics / RAGAS comparison in the framework.

## Relevance for RAG-NIMBF
Evaluation axis: direct evidence that RAGAS (which RAG-NIMBF uses via `ragas_enabled`) is unreliable on unanswerable/multiple-choice queries (46.0% overall, 11.7% on unanswerable). Motivates a evaluator-validation custom metric set; diagnosis-guided intervention selection is a meta-layer not expressible.

## Status log
- 2026-12-16 screened
