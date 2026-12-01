# 2611.35121 — Decision Models as Rerankers: Matching Commercial Rerank APIs at a Fraction of the Cost

**Link:** https://arxiv.org/abs/2611.35121 · 2026-11-25 · License CC BY 4.0 · PDF in `papers/2611.35121/paper.pdf`

## Core idea
Largest evaluation of non-generative "decision models" (yes/no per passage or multiple-choice per query, probability as relevance score) as rerankers: 22 setups / 19 models / 12 vendors vs nine dedicated rerankers on 35 test sets (TREC DL, BEIR, BRIGHT, full docs, long German docs, 2k-token RAG chunks).

## Key results (verbatim)
> "The best decision models, Perplexity Decider v1.2 and v1.3, score as well as the best commercial rerankers tested, at 20 to 45% of their cost." (Abstract)
> "Perplexity v1.2 with one question per passage reaches an nDCG@10 of 0.540 ... as do Voyage Rerank 3 and Cohere Rerank 4 Pro." (Abstract)
> "Decision models lead on reasoning-heavy queries, where 17 of the 22 setups score above the best dedicated reranker. On BEIR, dedicated rerankers lead by 0.02." (Abstract)
> "with multiple choice, some models score lower when the candidates arrive shuffled, so the candidates should keep the first-stage order." (Abstract)

## Rubric (7/10)
- A 1 — decision-model reranking as an API reranker option; incremental over the Jev reproducibility study.
- B 2 — 35 test sets, 3,315 queries, paired bootstrap, cost + latency per system.
- C 1 — per-set numbers published; API-dependent (proprietary vendors); 8 of 19 models open-weight.
- D 1 — best results need vendor APIs (cheap but external); open-weight variants exist.
- E 1 — API/OpenRouter rerankers not loadable as sentence-transformers CrossEncoder → needs a new reranker provider.

## Affected axis
Reranking (decision-model/API reranker provider — not expressible today).

## Source data (retrieved 2026-12-01)
Abstract + arxiv.org/html/2611.35121.
