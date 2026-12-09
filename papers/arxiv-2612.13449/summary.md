# Noesis: Enterprise Knowledge Retrieval Without Confabulation -- Conversations, Cross-Domain Synthesis, and Numerical Reasoning at Any Model Scale

**Score: 8/10** · [arXiv](https://arxiv.org/abs/2612.13449) · screened 2026-12-09

## Core idea
Evaluation paper for Noesis, a production deterministic-first retrieval system, across four enterprise regimes (multi-turn conversation, cross-domain synthesis, numerical reasoning, grounded single-shot work). The system itself is not described; the contribution is five published evaluation instruments plus measurements on seven domains with fully local models.

## Key results (verbatim quotes)
> "On two held-out corpora never seen before -- enterprise SEC filings and research papers -- the same 4B production system reaches 83.3% correct-or-partial, roughly nine times the bare 4B (9.2%) and 6.3 points above flat top-10 retrieval on the same model, with zero confabulated values." (Abstract)
> "We report verifiability -- the share of correct answers whose every number is traceable to source, on the adversarial TAT-QA sample: 89%, versus 56% for conventional retrieval." (Abstract)
> "on a 1,000-question public multi-hop benchmark, the production configuration -- local 35B on the agentic path -- is the best of four path x model cells (85.15% content accuracy)" (Abstract)

## Rubric
A 2 · B 2 · C 1 · D 2 · E 1 — A2 deterministic-first grounded retrieval + verifiability metric are new RAG techniques; B2 five batteries, seven domains, hand-judged gold answers; C1 evaluation batteries published, system proprietary; D2 all models local (4B-35B class); E1 the system itself is not benchmarkable, but the verifiability metric and certification protocol are portable Evaluation candidates.

## Affected axis
Evaluation

## Relevance for RAG-NIMBF
The deterministic-first architecture is closed (patent pending) and needs its own adapter → New-Techniques. The verifiability metric ('share of correct answers whose every number is traceable to source') is implementable as a RAG-NIMBF custom metric; the golden-answer certification protocol fits the Evaluation/Datasets axes.
