# Are LLM Rankers Worth It? Compact Fine-Tuned Rankers on Two Financial Retrieval Tasks

arXiv: https://arxiv.org/abs/2612.23681 · Score: 7/10 · 2026-12-15

## Core idea
On financial retrieval, fine-tuned compact MiniLM rerankers can match or beat LLM-based reranking pipelines (PRISM) when supervision is good — at a fraction of the cost. Value of LLM ranking depends on evidence accessibility and label quality.

## Key results (verbatim quotes)
> "our three-model MiniLM pipeline placed second among 50 teams (0.723 nDCG@5), above PRISM (0.712), with deterministic rankings and without its $0.146 per-query API cost" (Abstract)

> "PRISM, a published LLM pipeline, derives most of its FiQA gain from a stronger retriever (OpenAI text embeddings) rather than GPT-5 reranking" (Abstract)

## Rubric
A 2 · B 2 · C 2 · D 2 · E 2 — A=2: reranker-choice cost/quality trade-off for the Reranking axis; B=2: two retrieval settings, 50-team leaderboard, cost analysis; C=2: code released (github.com/hutuhehe/icaif25-agentic-retrieval-pipeline); D=2: MiniLM runs on CPU/consumer GPU; E=2: compact cross-encoder rerankers plug into `reranker_models` directly; also an evaluation-side finding (LLM reranking not always worth it).

## Relevance for RAG-NIMBF
Expressible: compare `reranker_models` (compact cross-encoder) vs none vs LLM-based variants; finding informs reranker axis design (small fine-tuned rerankers are a strong baseline config value).

## Status log
- 2026-12-16 screened
