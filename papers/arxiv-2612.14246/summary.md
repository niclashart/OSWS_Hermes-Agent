# BadCarrier: Exploiting GraphRAG Retrieval Interfaces for Prompt Injection

**arXiv:** https://arxiv.org/abs/2612.14246 · **Date:** 2026-12-10 · **Score:** 8/10
**Axis:** Evaluation · Code: https://github.com/st4ckoverf1ow/BadCarrier

## Core idea
Formalizes GraphRAG retrieval as query-to-graph mapping, propagation, graph-to-text projection and exploits the gap between the graph object ranked relevant and the text exposed to the LLM for prompt injection.

## Key results (verbatim quotes)
> "Across Microsoft GraphRAG, HippoRAG 2, and PropRAG on HotpotQA and 2WikiMultiHopQA, BadCarrier elicits a harmless marker from GPT-4o-mini in 52.1-92.9% of answers, exceeding the strongest baseline by 3.8-45.8 percentage points." (Abstract)

## Rubric score: 8/10
- A=2: clear new RAG technique / axis option
- B=2: multiple datasets, strong baselines
- C=1: code present, license/repo incomplete
- D=2: feasible on consumer GPU
- E=1: new component or provider needed

## Affected RAG-NIMBF axis
Evaluation
