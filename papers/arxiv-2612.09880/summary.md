# When Evidence Metrics Disagree? CEAP: Controlled Evaluation of Budgeted Multi-Hop QA — arxiv-2612.09880 (Score 7/10)

**Axis:** [[Evaluation]] · **Score:** 7/10 · [arXiv](https://arxiv.org/abs/2612.09880) · [HTML](https://arxiv.org/html/2612.09880)

## Core idea
CEAP (Controlled Evidence Allocation Evaluation Protocol) is an evaluation protocol for budgeted multi-hop RAG: it binds each evidence annotation to its source occurrence, checks the exact token count of the evidence actually shown to the reader, and runs controlled comparisons where one pipeline stage varies while alternatives are matched in number and length against a shared anchor. It targets the situation where evidence-coverage metrics and answer quality disagree and shows that the disagreement often comes from the match rule or unfair comparisons, not from the systems.

## Results
> "On HotpotQA, for example, changing the definition of a match shifted measured coverage even when predictions were held fixed." (Abstract)

> "sparse window selection within shared articles gained 2.52 F1 points over dense selection at a 192-token cap, but restricting both rankers to equal-length candidate windows on the same questions reduced that gap by 2.90 points, leaving its direction unresolved." (Abstract)

> "on MuSiQue, matching candidate counts and lengths largely removed the best-case advantage of an expanded proposal family." (Abstract)

## Rubric
A 2 · B 2 · C 2 · D 2 · E 1 — A=2: new evaluation protocol (Evaluation axis); B=2: three benchmarks (HotpotQA, MuSiQue, MultiHop-RAG), controlled ablations; C=2: protocol described in full, benchmark code released per paper claims; D=2: evaluation-only, no GPU need; E=1: CEAP's source-bound evidence matching + token-budget accounting goes beyond RAG-NIMBF's `custom_retrieval_metrics_mode` gold-doc metrics — new metric component needed.

## Relevance for RAG-NIMBF
RAG-NIMBF has hit@k/nDCG/gold-doc metrics but no token-budgeted, source-bound evidence accounting or matched-alternative comparisons. Fit check likely → `new-axis.md` (Evaluation: evidence-budget metric).

## Status log
- 2026-12-08 screened
