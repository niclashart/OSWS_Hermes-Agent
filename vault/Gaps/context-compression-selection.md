---
gap: context-compression-selection
title: "Context compression / selection under a token budget"
axis: New-Techniques
status: open
papers: 19
effort: M
first_seen: 2026-10-28
updated: 2026-12-28
tags: [rag-radar, gap, New-Techniques]
---
# Gap: Context compression / selection under a token budget

**Axis:** [[New-Techniques]] · **Papers:** 19 · **Effort:** M · **Status:** open

## What RAG-NIMBF would need
- Pipeline stage between reranking and prompt assembly with a `Compressor` / `ContextSelector` protocol (`compress(query, documents, budget) -> documents`), e.g. `benchmark/context_compression.py`
- Config keys `context_compressor` / `context_selection: none | truncation | bm25 | dense | dense-rerank | llmlingua2 | provence | <model id>`, `context_token_budget`, operating point (`conservative | balanced | aggressive`), candidate-pool size
- Variants: extractive compressors and evidence extractors (trim-1, LEAN, EffComp), set-aware selectors (Vernier, CURATOR decision models), CPU pre-prefill selectors (AtFree), claim extraction / context preparation, structure-completed evidence units rebuilt from page structure (`context_builder: raw | evidence-units`, needs `corpus_parser` structure retention)
- Generator-side variants that change the LLM interface: soft / latent compression (`soft:<model>`, optional test-time refinement), optical (pixel-space) prefix tokens, diffusion-based latent stitching, KV-cache evidence-chain reuse under a byte budget
- Metrics: token counts before/after, compression rate, compression-aware accuracy, evidence preservation (supporting-fact / needle recall) under budget, budgeted source-bound evidence metrics (`evidence_token_budget`); dataset adapters exposing evidence annotations
- Query-biased snippet / pre-computed section-summary context representations (`context_representation: full | extractive_snippet | abstractive_snippet | section_summary`)
- Loss-tolerance-conditioned per-chunk token budget for latent compression (MANTA)

## Why not expressible today
Context compression / selection under a token budget is on the not-expressible list in `reference/nimbf-capabilities.md`. The pipeline goes retrieval → optional reranker → prompt; `generation_context_k` only truncates the document count and nothing budgets tokens or swaps selection strategies.

## Evidence
| paper | screened | score | key result (verbatim quote, section) |
|---|---|---|---|
| [[arxiv-2610.37080]] | 2026-10-28 | 8 | "Across three question answering benchmarks, Tessera improves answer accuracy by 5 to 6 points on text and screenshot pipelines, consistently across readers, retrievers, and reader budgets." (Abstract) |
| [[hf-caveman-so_trim-1]] | 2026-11-01 | 8 | "It saves the most on long-document retrieval, where it removes most of the input and keeps the evidence." (model card) |
| [[arxiv-2611.02766]] | 2026-11-04 | 8 | "EffComp outperforms state-of-the-art prompt compression methods achieving the best trade-off between compression ratio and accuracy with minimal latency." (Abstract) |
| [[arxiv-2611.10238]] | 2026-11-11 | 8 | "BM25 achieves 0.921 supporting-fact recall on BABILong at 128K … and method rankings vary across evidence types and between evidence recall and downstream accuracy." (Abstract) |
| [[arxiv-2611.13675]] | 2026-11-11 | 9 | "OpticalRAG achieves the best compression-aware accuracy (CAP) on all three benchmarks while injecting only $16$ tokens, and improves the closed-book Qwen2.5-7B-Instruct backbone by $5.17$ points on LongBench-v2." (Abstract) |
| [[arxiv-2611.16366]] | 2026-11-13 | 7 | "CURATOR maintains a strong evidence discrimination capability as the number of candidates increases … and improves downstream RAG performance, particularly when the available context is limited." (Abstract) |
| [[arxiv-2611.22766]] | 2026-11-19 | 7 | "Experiments on five open-domain QA benchmarks show that StitchRAG consistently outperforms diverse multi-step and compression baselines." (Abstract) |
| [[arxiv-2612.00825]] | 2026-12-03 | 7 | "the published PISCO trails its raw-passage reader by 22–28 percentage points ... applying refinement to the published PISCO, xRAG, and ICAE recovers 17–57% of the gap on every new-information test set." (Abstract) |
| [[arxiv-2612.03679]] | 2026-12-03 | 7 | "LEAN achieves a CR of 78.25%, only 0.78 percentage points above the oracle ... reaching [semantic precision] 59.48 and SemF1 57.68" (Results) |
| [[2611.40954]] | 2026-12-04 | 9 | "Vernier beats offline builders by ≥+7.7 pp on LongMemEval-S with zero LLM builds" (Abstract) |
| [[arxiv-2612.09880]] | 2026-12-08 | 7 | "changing the definition of a match shifted measured coverage even when predictions were held fixed" (Abstract) |
| [[arxiv-2612.12984]] | 2026-12-09 | 8 | "With either generator the answer written from claims is preferred, by a similar margin, but claims do not make up for the weaker generator: GPT-5.6 Terra on documents beats Gemma 4 31B on claims on 116 of 119 narratives." (Abstract) |
| [[2612.14279]] | 2026-12-10 | 8 | "AtFree is empirically feasible under a 95% score-retention criterion relative to Full Prompt in all 17 backbone--dataset pairs and records the largest observed end-to-end time-to-first-token (TTFT) speedup in 15." (Abstract) |
| [[2612.14415]] | 2026-12-10 | 8 | "On five structured-evidence QA tasks with two decoders and exact 128/256/512-token caps, ProofKV is the best compact method in every cell: +13.32 F1 over same-scorer independent ranking and +19.33 over LLMLingua-2 at identical token counts" (Abstract) |
| [[arxiv-2612.28510]] | 2026-12-18 | 8 | "all redundancy-aware strategies reduce semantic redundancy … by up to 35.9% in the extractive setting and up to 46.5% in the abstractive one, at the cost of a moderate drop in BERTScore. (Abstract)" |
| [[arxiv-2612.18709]] | 2026-12-14 | 9 | "R3Trace improves over the strongest baselines by an average relative gain of 20% in answer accuracy, 12% in evidence F1, and 28% in evidence recall, all while remaining inspectable (Abstract)" |
| [[arxiv-2612.20687]] | 2026-12-15 | 7 | "Across three Qwen3.5 model sizes, MSFC scores higher on both metrics than Zero-Memory, Static-Memory, Dense-Select, Sparse-Select (BM25), and the two cluster-based baselines. (Abstract)" |
| [[arxiv-2612.32455]] | 2026-12-25 | 8 | "MANTA consistently outperforms existing context compression methods across different compression ratios, improving average token-F1 by 9.3% relative in domain and 5.4% out of domain over the strongest compression-matched baseline." (Sec. Abstract) |
| [[arxiv-2612.33889]] | 2026-12-25 | 7 | "no snippet method consistently improved answer accuracy over the original pages. Extractive snippets cut query-time latency by over 75%, but at substantially lower accuracy." (Sec. Conclusion) |

## Effort & dependencies
Medium (~3–5 days for the protocol + one extractive adapter and token logging; evidence-annotation metrics ~1–2 weeks). Text-in/text-out compressors fit the protocol directly; soft, optical, latent-stitching and KV-cache variants need generator-provider changes (L) and are only worth it with open weights. Overlaps with token-budget needs in [[llm-reranker-cascade]] (assessment) and [[conversational-memory]].

## Status log
- 2026-12-15 migrated from proposals/*/new-axis.md (14 papers)
- 2026-12-21 added [[arxiv-2612.28510]]
- 2026-12-21 added [[arxiv-2612.18709]]
- 2026-12-21 added [[arxiv-2612.20687]]
- 2026-12-28 +2: [[arxiv-2612.32455]], [[arxiv-2612.33889]]
