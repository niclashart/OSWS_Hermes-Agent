# Near-Miss Context Contamination and Language-Asymmetric Evidence Arbitration in LLMs

**arXiv:** https://arxiv.org/abs/2612.19806 · 2026-12-12 · Purbey et al. (EMNLP 2026) · CC-BY 4.0

## Core idea
Generator-side robustness study for multilingual RAG: (1) near-miss contamination — true, relation-matched context about a nearby (wrong) entity already raises distractor adoption before any contradiction appears; (2) language evidence arbitration — when English and local-language evidence disagree, preference is model-family dependent (GPT-5.4-mini → English; DeepSeek → local language), and a label-only control shows evidence labeled "English" is over-trusted, with 95% bootstrap CIs excluding zero in all 16 model-language pairs.

## Results
> "Across Mintaka and PopQA, this context raises distractor adoption before any direct contradiction is introduced, and the effect persists across every tested model and language." (Abstract)
> "we find that evidence labeled as English is over-trusted, with 95% bootstrap confidence intervals excluding zero across all 16 model-language pairs." (Abstract)

## Rubric
A 2 · B 2 · C 1 · D 2 · E 1 — new evaluation protocol for RAG robustness (distractor adoption under near-miss context, language arbitration); strong controls and statistics across two datasets and many models; no code released; runs via hosted APIs; implementable as a custom metric but needs a new contaminated-corpus builder.

## Relevance for RAG-NIMBF
Evaluation axis: a "near-miss distractor adoption rate" is implementable as a custom metric (compare answer entities against near-neighbor distractor passages); multilingual conflicting-evidence variants need a new dataset adapter. Weekly fit-check candidate (likely `new-axis.md` for the corpus construction part).

## Status log
- 2026-12-15 screened (score 8, relevant)
