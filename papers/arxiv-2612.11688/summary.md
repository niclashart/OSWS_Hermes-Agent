# Credit Without Context: Rethinking Execution Accuracy in Retrieval-Augmented Text-to-SQL

**Score: 8/10** · [arXiv](https://arxiv.org/abs/2612.11688) · screened 2026-12-09

## Core idea
Shows that execution match (EX) on public text-to-SQL benchmarks credits answers built from tables or identifier values the retriever never supplied. Proposes GEX (grounded execution match), computed offline from saved SQL with a grounding gate, and GDM for teams scoring their own systems, reporting the ungrounded share as deployment risk.

## Key results (verbatim quotes)
> "Public EX overstates the copy's execution match by 10.0 points for Claude Sonnet 5.5 and 2.9 for GPT-5.4 (all conditions), and by 40.0 and 14.0 points on incomplete top-5 retrievals." (Abstract)
> "Across three retrieval changes per model, GEX estimates effects on the copy with a mean absolute error of 1.2 points versus 4.9 for EX" (Abstract)
> "On an audit sample drawn before GEX was refined, a three-family LLM-judge panel finds initial GEX credit deserved 92.3% of the time, versus 82.2% for EX" (Abstract)

## Rubric
A 2 · B 2 · C 1 · D 2 · E 1 — A2 grounding-gated evaluation metrics are a new Evaluation option directly about retrieval-RAG credit assignment; B2 two frontier models, five retrieval conditions (BM25/hybrid/RRF/reranked), transformed-copy transfer test, pre-declared audits; C1 scorer described in Appendix D, code release unclear, CC-BY 4.0 paper; D2 metric makes no model calls, runs on one CPU in <20 min; E1 needs a custom metric plus a text-to-SQL dataset adapter.

## Affected axis
Evaluation

## Relevance for RAG-NIMBF
Directly relevant to Evaluation: a grounding-gated custom metric (GDM-style) over any generation task would separate retrieval success from model recall. Implementable as `custom_metrics` plugin (no model calls), but the text-to-SQL dataset side needs a new dataset adapter → New-Techniques for the adapter, metric itself feasible.
