# 2611.36774 — CLASH: Contradiction Detection in Multi-Document Policy Corpora

**Link:** https://arxiv.org/abs/2611.36774 · 2026-11-27 · PDF in `papers/2611.36774/paper.pdf`

## Core idea
Two-stage LLM framework for finding contradicting clauses across many documents: (1) retrieve potentially conflicting pairs with context-enriched embeddings + contradiction-aware reranking, (2) verify each surviving pair within its source document context.

## Key results (verbatim)
> "On two multi-document policy corpora and a contract corpus, CLASH achieves F1 scores between .840 and .921, while natural language inference (NLI) and whole-document prompting reach at most .340 in matched comparisons." (Abstract)
> "The gain comes from giving the model document context at both stages." (Abstract)

## Rubric (7/10)
- A 2 — context-enriched retrieval + contradiction-aware reranking over a corpus (new retrieval technique).
- B 2 — 3 corpora, NLI + whole-document prompting baselines, 5 verified real contradictions.
- C 1 — no code release stated.
- D 2 — LLM-based, feasible with open models.
- E 1 — contradiction-aware reranking is not a NIMBF config; needs a new retrieval/reranking component.

## Affected axis
New-Techniques (contradiction-targeted retrieval and context-enriched reranking).

## Source data (retrieved 2026-12-01)
Abstract + arxiv.org/html/2611.36774.
