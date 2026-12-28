---
gap: graph-retrieval
title: "Graph / knowledge-graph retrieval"
axis: Retrieval
status: open
papers: 17
effort: L
first_seen: 2026-11-11
updated: 2026-12-28
tags: [rag-radar, gap, Retrieval]
---
# Gap: Graph / knowledge-graph retrieval

**Axis:** [[Retrieval]] · **Papers:** 17 · **Effort:** L · **Status:** open

## What RAG-NIMBF would need
- Graph index built at ingestion: OpenIE / entity-relation extraction, subject–document ontology (no-LLM variant), optional ontology induction (`kg_ontology: none | autoinduced | fixed`), document-level evidence links, n-ary hyperedges
- Option to plug a pre-built / external KG (`graph_source: built | external`, `retrieval_kg_endpoint`, `retrieval_kg_mode: none | plan_parse`)
- Graph retrievers as `retrieval_strategy` values or a `rag_system_adapter: graph-*` plugin: hop-chain scoring with the existing cross-encoder (`graph_chain_max_hops`, `graph_chain_beam`), PPR, subgraph similarity, typed set-expression traversal (`ontology_mode: light | heavy`), KG-plan-filtered dense retrieval, `retrieval_graph_expansion` after first-stage retrieval, latent-perspective triplet scoring
- Tool-navigation agent over a KG in the MCP agentic mode
- Evidence-intervention layer on the graph (`evidence_intervention: none | severed_path | distractors | hub | counterfactual`)
- Metrics: index build cost (LLM calls, tokens, $), deletion correctness (graph after delete ≡ fresh index), complete-evidence recall, rule-violation rate
- Dataset adapters: MuSiQue / HotpotQA / 2WikiMultiHopQA (via `hf-generic`), TUSI, Text2KGBench / MINE, biomedical QA
- Graph-based set-level top-k selection after scoring (KNIT)
- Offline-compiled passage-to-passage edges with cheap online propagation (HighwayRAG)
- Triplet second index searched by the same BM25 + dense + reranker pipeline, no graph store (`retrieval_secondary_index: triplets`)

## Why not expressible today
Graph RAG / knowledge-graph retrieval is on the "Not expressible today" list in `reference/nimbf-capabilities.md`; `retrieval_strategy` offers only `similarity`, `mmr` and LLM multi-hop follow-ups over a flat vector index, and there is no graph store or graph ingestion stage.

## Evidence
| paper | screened | score | key result (verbatim quote, section) |
|---|---|---|---|
| [[arxiv-2611.11010]] | 2026-11-11 | 8 | "Lightfoot builds the cheapest index on all three datasets, 26-31% below HippoRAG 2 and 3-6x below LightRAG and fast-graphrag" (Abstract) |
| [[arxiv-2611.15467]] | 2026-11-13 | 8 | "On MINE, knowledge graphs organized using an ontology built by AutoOntic achieve 88% retrieval accuracy." (Abstract) |
| [[arxiv-2611.21823]] | 2026-11-19 | 8 | "Experimental results demonstrate that incorporating graph-based relations improves retrieval recall by up to 8 percentage points compared to standard baselines." (Abstract) |
| [[arxiv-2611.25229]] | 2026-11-22 | 7 | — |
| [[arxiv-2611.27350]] | 2026-11-24 | 8 | "it improves controlled-state accuracy from 57.17% to 62.78% (+5.61 points; question-clustered 95% CI [+5.04, +6.17]) and broken-state accuracy from 55.41% to 67.85%." (Abstract) |
| [[arxiv-2611.30588]] | 2026-11-25 | 7 | "SuSi-RAG improves top-1 retrieval accuracy from 61.5% to 96.2% and expert-rated answer quality from 44.9% to 84.1% against a vector-based baseline." (Abstract) |
| [[arxiv-2611.31771]] | 2026-11-25 | 8 | "we reach 62.5 / 75.1 EM/F1 on HotpotQA, 73.5 / 81.0 on 2WikiMultiHopQA, and 37.1 / 50.0 on MuSiQue, ahead of reproduced HippoRAG2, T²RAG, and IRCoT on all three benchmarks." (Abstract) |
| [[2611.35414]] | 2026-12-01 | 8 | "SHREK performs within 1.1 Token F1 points of HippoRAG 2 on average, surpasses it on PopQA by 6.6 points and HotpotQA by 1.9 points, and scores above our dense retrieval baseline on all four multi-hop datasets." (Abstract) |
| [[2612.05414]] | 2026-12-04 | 8 | "Light Mode reaches 86.48% macro Recall@5 (+12.64 pp EM / +13.98 F1 in same-reader QA)" (Abstract) |
| [[2612.05509]] | 2026-12-04 | 8 | "PharmkGPT achieved 95.62% accuracy, exceeding the strongest evaluated RAG baseline, HippoRAG2 (88.38%), by 7.23 percentage points" (Results) |
| [[arxiv-2612.11687]] | 2026-12-09 | 8 | "MedNav improves micro-F1 over retrieval augmentation by 3.9 to 25.0 points, reaching 74.6, with no NCCI, add-on, or unit-limit violations" (Abstract) |
| [[2612.15075]] | 2026-12-10 | 7 | "Graph expansion improved Complete Evidence Recall by 28.5 and 28 percentage points in Persian and English" (Abstract) |
| [[arxiv-2612.16054]] | 2026-12-11 | 8 | "On standard PubMedQA, the full four-layer model achieves ≈94% Blind Judge Faithfulness, ≈96% Clinical Correctness, and 100% Decision Accuracy, outperforming both Okapi BM25 (≈82%/82%/83%) ... while collapsing 95% bootstrap confidence intervals from ±25% to ±3%." (Abstract) |
| [[arxiv-2612.30020]] | 2026-12-26 | 7 | "KNIT raises it on all 25 pipeline-corpus pairs, significantly on 23. On the three Wikipedia corpora, the average gain is 10.6 to 13.7 points." (Abstract) |
| [[arxiv-2612.36692]] | 2026-12-24 | 9 | "The walk raised macro Recall@5 from 70.3 to 80.4 (+10.08 points, 95% CI [9.23, 10.92]), with gains on every dataset" (Abstract) |
| [[arxiv-2612.36907]] | 2026-12-24 | 7 | "Controlled experiments on MuSiQue show a 13.3-fold propagation-module speedup over original-graph PPR with nearly unchanged coverage." (Abstract) |
| [[arxiv-2612.40121]] | 2026-12-26 | 7 | "inlining the identical verbalized triplets into document bodies lowers retrieval below the text-only baseline, while indexing them separately raises recall@10 by +9.1pp on a 762-query gold set." (Abstract) |

## Effort & dependencies
Large (~2–3 weeks for a first generic graph adapter; most per-paper estimates are L). Build one shared graph component (index + store + traversal interface) and add the paper-specific traversal policies as values; reuses the cross-encoder reranker and `llm_models`. Open: which graph store (in-memory vs. external), and reduced corpus scale for >24 GB setups. Prerequisite for the graph part of [[conversational-memory]] (CompassRAG) and [[robustness-poisoning]] (BadCarrier).

## Status log
- 2026-12-15 migrated from proposals/*/new-axis.md (13 papers)
- 2026-12-28 +4: [[arxiv-2612.30020]], [[arxiv-2612.36692]], [[arxiv-2612.36907]], [[arxiv-2612.40121]]
