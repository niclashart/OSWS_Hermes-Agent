# R3Trace: Inspectable Long-Context Reasoning with Evidence Attribution (arxiv-2612.18709)

arXiv: https://arxiv.org/abs/2612.18709 · Code: https://github.com/michaeltheologitis/r3trace (MIT) · PyPI: r3trace

## Core idea
A QA system over very large corpora (≈1.4M tokens) that replaces flat retrieval with hierarchical context organization (iterative summarization rounds) plus a novel multi-stage evidence-attribution pipeline: every intermediate artifact stores its supporting source quotes and dependencies, so the final answer can be recursively traced back to source passages through a visual dependency graph — inspectable by non-experts.

## Results
> "Across four Gemma-4 models, R3Trace improves over the strongest baselines by an average relative gain of 20% in answer accuracy, 12% in evidence F1, and 28% in evidence recall, all while remaining inspectable" (Abstract / Sec. 1)
> "We run each configuration ten times and use gpt-6-luna ... to grade each answer" (App. D; LLM judge validated, κ = 0.75/0.83 vs. two authors)
> "For Gemma-4-26B-A4B, increasing the number of summarization rounds from one to two substantially improves the score (from 0.30±0.15 to 0.75±0.13)" (App. D)

## Rubric score: 9/10
- A 2 — new RAG technique: hierarchical context organization + evidence-attribution graph; may need new axis(es) (context compression/organization, attribution metrics).
- B 2 — QA benchmark over 1.4M tokens; baselines include deep research agents, coding agents, and RAG baselines; 10 runs/config with judge validation and SEs.
- C 2 — code under MIT License, standalone apps, PyPI package, eval code released.
- D 2 — runs with Gemma-4 models up to 26B-A4B (MoE, ~4B active); feasible on consumer GPU/Ollama-class hardware.
- E 1 — the pipeline is a system-level chain (summarization rounds + attribution), not a single config value; a new adapter/axis would be needed. Attribution metrics (evidence F1/recall) could map to custom metrics.

## Affected axis
New-Techniques (context organization / evidence attribution; Evaluation axis for evidence F1/recall metrics)

## Relevance for RAG-NIMBF
Not expressible as a single-axis change: needs a new RAG-System adapter value (hierarchical summarization pipeline) and new evidence-attribution metrics. Weekly fit check: new-axis.md.
