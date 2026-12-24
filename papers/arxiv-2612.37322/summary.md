# Recursive Label-Driven Retrieval for Multi-Hop Question Answering (arxiv-2612.37322)

**Source:** https://arxiv.org/abs/2612.37322 · **Score:** 8/10 · **Axis:** Retrieval

## Core idea
REGLAR extracts entities from the query, retrieves documents whose titles/labels match, re-extracts entities from them and repeats (fixed depth or until convergence). No graph or training; needs a label index and one LLM call per round.

## Key results (verbatim)
> "The convergent variant reaches 72.60% EM and 78.50% F1 on 2WikiMultiHopQA" (Abstract)

> "increasing the fixed depth beyond d=1 produces relatively small and non-monotonic changes" (Sec. 4.2)

> "WebRAG is significantly better on HotpotQA" (Sec. 4.1)

## Rubric
- A 2: new multi-hop retrieval technique
- B 2: 2WikiMultiHopQA, HotpotQA, MuSiQue vs BM25, DenseRAG, IRCoT, WebRAG
- C 2: code at github.com/mehrshaad/REGLAR, MIT LICENSE file
- D 1: entity extraction evaluated only with GPT-4.1-mini (Qwen3-8B tested as reader only)
- E 1: needs a label-matching retrieval component

## Relevance for RAG-NIMBF
Retrieval axis; `retrieval_multihop` exists, but title/label-matched entity expansion does not.
