# Are We Done with Multi-Hop RAG? An Evidence-Ladder Audit of Five QA Benchmarks (arxiv-2612.35738)

**Source:** https://arxiv.org/abs/2612.35738 · **Score:** 7/10 · **Axis:** Evaluation

## Core idea
Holds the reader fixed and varies only evidence (none, dense, HippoRAG 2, strongest pipeline, gold) to test whether a benchmark still measures retrieval.

## Key results (verbatim)
> "On three benchmarks, the strongest pipeline improves on dense retrieval by at most 3.5 F1 for two reader families" (Abstract)

> "Questions that explicitly name every entity they need as evidence show no detectable gain from stronger retrieval." (Abstract)

> "the embedder dominates: NV-Embed-v2 raised MuSiQue dense recall@5 by 17.1 points over e5-large-v2" (Sec. 4)

## Rubric
- A 2: new evaluation protocol
- B 2: MuSiQue, 2Wiki, HotpotQA, NQ, PopQA vs dense, BM25, HippoRAG 2
- C 0: code 'will be released'
- D 2: Qwen3.6-27B and Phi-4 in 4-bit
- E 1: needs oracle-evidence rung

## Relevance for RAG-NIMBF
Evaluation/Datasets axis: decides which multi-hop sets can separate retrieval variants.
