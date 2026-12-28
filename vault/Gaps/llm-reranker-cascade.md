---
gap: llm-reranker-cascade
title: "LLM / generative reranker providers and reranker cascades"
axis: Reranking
status: open
papers: 17
effort: M
first_seen: 2026-10-30
updated: 2026-12-28
tags: [rag-radar, gap, Reranking]
---
# Gap: LLM / generative reranker providers and reranker cascades

**Axis:** [[Reranking]] · **Papers:** 17 · **Effort:** M · **Status:** open

## What RAG-NIMBF would need
- Reranker provider kinds beside `CrossEncoder` in `benchmark/reranker.py`: generative yes/no log-odds scorer (Qwen3-Reranker style, optional PEFT/LoRA adapter, `reranker_prompt_instruct`, `reranker_max_input_tokens`), LLM pointwise (single assessment pass), LLM listwise (with dealing schedule / window config), clause-decomposition judge, generator-trace + scorer listwise
- `reranker_models` as an ordered list (cascade) with `reranker_stage_budgets` (e.g. `[100, 20]`), optional learned pre-filter (`rerank_prefilter: none | learned-approx`, `prefilter_keep_fraction`)
- `reranker_scope: post_retrieval | per_round` to rerank inside the multi-hop loop
- Decision outputs: `reranker_decision_threshold` (keep/discard) and `reranker_answer_trigger` (abstain when max P(yes) is below threshold); `context_token_budget` for assessment
- Logging of per-query LLM reranker calls / tokens / energy into efficiency tracking
- Metrics: instruction-following (clause-satisfaction rate), citation-share Spearman (needs engine-citation labels dataset)
- White-box (transformers) attribution reranker using hidden states and OV-circuit projections
- Reasoning setwise LLM reranker with token-cost reporting

## Why not expressible today
`reference/nimbf-capabilities.md`: `reranker_models` accepts only `huggingface:` sentence-transformers `CrossEncoder` models, one model, "LLM rerankers = new provider". Causal-LM yes/no rerankers loaded as CrossEncoder produce garbage; listwise, cascaded or decision-thresholded reranking has no config key.

## Evidence
| paper | screened | score | key result (verbatim quote, section) |
|---|---|---|---|
| [[2610.38090]] | 2026-10-30 | 8 | "A Qwen3-Reranker-4B fine-tuned with low-rank adapters on teacher labels for other GEO-Bench queries, released as GEO Citation Ranker 4B, reaches 0.542 to 0.549 across three seeds" (Abstract) |
| [[arxiv-2611.02550]] | 2026-11-04 | 9 | "our 4B variant exceeds the strongest baseline by 3.11 NDCG@10 points on average, and even our 0.6B variant surpasses rerankers with up to 32B parameters." (Abstract) |
| [[arxiv-2611.03179]] | 2026-11-04 | 8 | "DMReranker reaches a macro WISE of 50.9 over all six InfoSearch dimensions while keeping original-mode nDCG@10 at 82.9." (Abstract) |
| [[arxiv-2611.10405]] | 2026-11-11 | 9 | "the 0.6B variant reaches 70.96 Avg. to surpass 1B–4B active-parameter baselines, the 4B variant reaches 73.63 Avg. to outperform the 8B teacher (72.68), and the 8B variant achieves a state-of-the-art 74.21 Avg." (Abstract) |
| [[arxiv-2611.16488]] | 2026-11-13 | 7 | "LAAM achieves 87% of average P@10 achieved by DeepSeek's reranking (0.459 vs. 0.526), while requiring only 3.3% of the per-query energy consumption." (Abstract) |
| [[arxiv-2611.22392]] | 2026-11-19 | 9 | "In existing schedules such as BlitzRank, dealing reduces repair calls from 59% of queries to 14%, improving latency with no significant change in quality." (Abstract) |
| [[arxiv-2611.32917]] | 2026-11-25 | 7 | "improves GPT-5.4 Mini's accuracy from 73.9% to 84.7% while reducing search calls from 23 to 14." (Abstract) |
| [[arxiv-2611.33844]] | 2026-11-26 | 8 | "On NoLiMa 32K with Gemma, inserting these scorers before CrossEncoder or Provence improves answer accuracy by 4.02-9.43 percentage points while accelerating online pruning by 1.57-1.88x relative to the corresponding reranker alone." (Abstract) |
| [[2611.37839]] | 2026-12-01 | 8 | "The gain comes chiefly from which documents enter the context and tends to be largest under tight budgets." (Abstract) |
| [[arxiv-2612.00868]] | 2026-12-03 | 7 | "our 4B model outperforms open rerankers and matches or outperforms frontier decision models on tasks such as answer triggering, budget constraints, and decisions across broad retrieval tasks, while ranking at least as well." (Abstract) |
| [[arxiv-2612.18476]] | 2026-12-14 | 8 | "Across diverse generative listwise rerankers spanning 4B and 7B models, AGLET delivers consistent ranking improvements across all evaluated models (Abstract)" |
| [[arxiv-2612.22833]] | 2026-12-16 | 8 | "the cheapest tested decision model, pplx-decider, exceeds Cohere Rerank 5 Pro and Voyage rerank-3 … by 1.8 and 0.6 points in four-benchmark average nDCG@10, respectively, at only 59% and 52% of their API cost (Abstract)" |
| [[arxiv-2612.23681]] | 2026-12-16 | 7 | "our three-model MiniLM pipeline placed second among 50 teams (0.723 nDCG@5), above PRISM (0.712), with deterministic rankings and without its $0.146 per-query API cost (Abstract)" |
| [[arxiv-2612.25077]] | 2026-12-16 | 7 | "tQL substantially improves the estimation of relevance-based LMs … boosting average nDCG@10 across all four combinations of first-stage retriever (BM25 or QL) and relevance model (RM1 or RM3). (Sec. 1)" |
| [[hf-srpone_zoowork-instinct-reranker-4b]] | 2026-12-18 | 8 | "Set F1 67.2 vs 55.0 and abstention 75.3 vs 65.1 for Qwen3-Reranker-4B. (Model card)" |
| [[arxiv-2612.34997]] | 2026-12-25 | 9 | "OVHead achieves the highest average NDCG@10 on all three backbones, reaching 49.33 on SmolLM3-3B, 53.44 on Qwen3-4B-Instruct, and 53.30 on Llama-3.1-8B-Instruct." (Sec. 4.2) |
| [[arxiv-2612.36112]] | 2026-12-24 | 7 | "on BRIGHT the 14B GRPO model improves on SFT by .040 (reported: .038)" (Abstract) |

## Effort & dependencies
Medium (~1 week for a generic generative/LLM provider + cascade list; single provider classes are 3–5 days each). Reuses the existing `Reranker` protocol and `llm_models` plumbing. The learned pre-filter (arXiv:2611.16488) is blocked on a proprietary teacher and unreleased weights. Late-interaction rerankers are tracked in [[late-interaction-retrieval]].

## Status log
- 2026-12-15 migrated from proposals/*/new-axis.md (10 papers)
- 2026-12-21 added [[arxiv-2612.18476]]
- 2026-12-21 added [[arxiv-2612.22833]]
- 2026-12-21 added [[arxiv-2612.23681]]
- 2026-12-21 added [[arxiv-2612.25077]]
- 2026-12-21 added [[hf-srpone_zoowork-instinct-reranker-4b]]
- 2026-12-28 +2: [[arxiv-2612.34997]], [[arxiv-2612.36112]]
