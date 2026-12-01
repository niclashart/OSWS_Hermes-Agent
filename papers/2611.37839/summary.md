# 2611.37839 — A Single Pass Captures the Gain of Document Assessment in RAG

**Link:** https://arxiv.org/abs/2611.37839 · 2026-11-27 · PDF in `papers/2611.37839/paper.pdf`

## Core idea
Matched-protocol study of document assessment (LLM scoring of retrieved candidates before generation). A single relevance-judgment pass captures the whole gain; repeated judgments, extra assessor roles and answer voting multiply LLM calls without reliable further gain. Gain comes from which documents enter the (budget-limited) context. Adds a label-free score-entropy pilot to pick the recipe to validate first.

## Key results (verbatim)
> "a single assessment pass, such as one relevance judgment for each document, captures the gain of assessment, whereas repeated judgments, extra roles, and answer voting multiply the calls without a reliable further gain." (Abstract)
> "The gain comes chiefly from which documents enter the context and tends to be largest under tight budgets." (Abstract)

Setup: 5 open-weight LLMs (Mistral-7B, Llama-3.1-70B-AWQ, Qwen3-4B/8B, R1-Distill-8B) on CONFLICTS, RAMDocs, NQ Open + held-out TriviaQA/MuSiQue/AmbigQA.

## Rubric (8/10)
- A 2 — LLM-based context/document selection under a budget = known NIMBF gap (new technique).
- B 2 — matched protocol, 3+3 benchmarks, 5 models, budget sweeps, selection-only control.
- C 1 — open-weight models; no code release stated.
- D 2 — 7B/8B models, quantised 70B, vLLM.
- E 1 — assessment stage is not a NIMBF config key; needs a new component (context-selection adapter).

## Affected axis
New-Techniques (LLM document assessment / context selection under budget).

## Source data (retrieved 2026-12-01)
Abstract + arxiv.org/html/2611.37839.
