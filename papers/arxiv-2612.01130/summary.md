# Benchmarking Small Language Models for Legal RAG: Structural Validity, Citation Compliance, and Inference Efficiency (arXiv 2612.01130)

## Core idea
Benchmarks five SLMs in a local legal RAG pipeline (BM25 over FIRE 2019 AILA, llama.cpp), scoring structural usability, citation-grounded response rate, citation precision, and throughput as separate dimensions.

## Key results
> "Qwen2.5-1.5B achieved a structural usability rate of 1.00 but a citation-grounded response rate of 0.16." (Abstract)

> "Llama-3.2-1B achieved a structural usability rate of 0.92 and the highest mean end-to-end throughput (6.21 tokens/s), while Phi-3 Mini Q4 had the highest citation-grounded response rate (0.38) but the greatest mean time to first token (69.11 s)." (Abstract)

## Rubric score: 7/10
A 2 — SLM comparison for legal RAG with citation-behaviour metrics (Generator/Evaluation axis). B 2 — five models, shared retrieval+generation protocol, distinct-metric analysis. C 1 — code/dataset availability partial. D 2 — llama.cpp/quantised SLMs, trivially consumer-grade. E 2 — expressible: `llm_models` via Ollama, BM25-ish corpus via jsonl, citation metric as a custom metric.

## Affected axis
Generator (`llm_models`, `llm_performance_*`); Evaluation (citation-grounded rate = new custom metric); Prompting (`cited`).

## Relevance for RAG-NIMBF
Experiment is expressible: `prompt_templates: [cited]`, small Ollama SLMs, plus one new custom metric (citation-grounded response rate over gold retrieved docs — related to existing `gold_doc` mode).
