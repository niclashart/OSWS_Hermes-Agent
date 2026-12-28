---
gap: grounding-abstention-metrics
title: "Grounding, hallucination, attribution and abstention metrics"
axis: Evaluation
status: open
papers: 10
effort: S
first_seen: 2026-11-02
updated: 2026-12-28
tags: [rag-radar, gap, Evaluation]
---
# Gap: Grounding, hallucination, attribution and abstention metrics

**Axis:** [[Evaluation]] · **Papers:** 10 · **Effort:** S · **Status:** open

## What RAG-NIMBF would need
- Custom-metric plugins (existing `custom_metrics` interface): hallucination subtype (`hallucination_taxonomy`), reference-free completeness (response / field level), part-level grounding (`dataset_part_field`), supported-claim / attribution rate, citation faithfulness (cited source supports the claim), number-source traceability, provenance-violation rate, grounding-gated execution accuracy for text-to-SQL
- Abstention evaluation with content-sufficiency labels: `abstention_label_mode: gold_doc | content_sufficiency | both`, `sufficiency_judge`, `sufficiency_gate_source: judge | retrieval_score`; abstention precision and answerability AUROC
- Independent verifier component (separate context from the writer)
- Dataset adapters: web attribution / abstention probes, claim-verification sets, text-to-SQL (schema + execution harness), financial hallucination (PHANTOM)
- White-box hallucination probe over attention-head outputs (needs generator internals, not possible via Ollama/OpenAI API)

## Why not expressible today
Hallucination-specific metrics beyond RAGAS faithfulness are on the not-expressible list in `reference/nimbf-capabilities.md`; refusal detection and `gold_doc` retrieval metrics exist, but abstention is scored against gold-document presence only and there is no per-claim / per-type grounding metric.

## Evidence
| paper | screened | score | key result (verbatim quote, section) |
|---|---|---|---|
| [[arxiv-2610.40966]] | 2026-11-02 | 9 | "The stronger the retriever, the larger the share of no-gold contexts that still contain the answer (28% to 72%) and the lower the shortcut's precision (.68 to .10; .70 to .21 under the audit)." (Abstract / Sec. 4) |
| [[arxiv-2611.02258]] | 2026-11-07 | 8 | "type-level evaluation exposes detector weaknesses that aggregate metrics conceal." (Abstract) |
| [[arxiv-2611.19900]] | 2026-11-19 | 8 | "The two simple baselines are well attributed: 98% of their judged claims are supported by the page they cite, and they decline every field of every fictitious company." (Abstract) |
| [[arxiv-2611.25071]] | 2026-11-21 | 8 | "Laya routed better than Mistral-7B (0.85 vs. 0.52; overall 0.86 vs. 0.68, McNemar p=0.0003)" (Abstract) |
| [[arxiv-2611.33428]] | 2026-11-27 | 8 | "Without an explicit instruction to stay within the material, both models fill most gaps from their own knowledge (unsupported-claim rates of 0.71 and 0.90). One added sentence instructing them to answer only from the material brings these rates to 0.00 and 0.06." (Abstract) |
| [[2611.41053]] | 2026-12-04 | 7 | "retrieval parameters materially affect completeness and cost, and that the proposed framework provides a practical way to compare configurations without annotated reference answers." (Abstract) |
| [[arxiv-2612.11688]] | 2026-12-09 | 8 | "Public EX overstates the copy's execution match by 10.0 points for Claude Sonnet 5.5 and 2.9 for GPT-5.4 (all conditions), and by 40.0 and 14.0 points on incomplete top-5 retrievals." (Abstract) |
| [[arxiv-2612.13449]] | 2026-12-09 | 8 | "On two held-out corpora never seen before -- enterprise SEC filings and research papers -- the same 4B production system reaches 83.3% correct-or-partial, roughly nine times the bare 4B (9.2%) and 6.3 points above flat top-10 retrieval on the same model, with zero confabulated values." (Abstract) |
| [[2612.14537]] | 2026-12-10 | 8 | "Increasing retrieval depth does not reliably improve Macro-F1" (Abstract) |
| [[arxiv-2612.34434]] | 2026-12-25 | 7 | "Across four RAG hallucination benchmarks and three model families, HeadAxis performs strongly against existing white-box detectors, including both headwise probing and response-pooling baselines." (Sec. Conclusion) |

## Effort & dependencies
Small per metric (~3–5 days each: one custom-metric class + judge prompt + aggregation); dataset adapters (text-to-SQL execution harness, web probes) are the larger part. Composes with the existing Evaluation axis.

## Status log
- 2026-12-15 migrated from proposals/*/new-axis.md (9 papers)
- 2026-12-28 +1: [[arxiv-2612.34434]]
