---
gap: multimodal-retrieval
title: "Multimodal (image / visual-document) retrieval, reranking and evaluation"
axis: New-Techniques
status: open
papers: 5
effort: L
first_seen: 2026-11-19
updated: 2026-12-21
tags: [rag-radar, gap, New-Techniques]
---
# Gap: Multimodal (image / visual-document) retrieval, reranking and evaluation

**Axis:** [[New-Techniques]] · **Papers:** 5 · **Effort:** L · **Status:** open

## What RAG-NIMBF would need
- Parsing stage that retains page images (`corpus_parser`) and an image-passage representation through retrieval
- Reranker provider accepting (query, image) pairs with `reranker_input: text | image | text+image`
- Visual multi-vector retrieval (SAE-compressed page-token codes, MaxSim reconstruction) — builds on [[late-interaction-retrieval]]
- Multimodal dataset adapters (ViDoRe, MIPR) with multi-solution ground truth; modality-perturbation harness and modality-weight metric

## Why not expressible today
RAG-NIMBF's pipeline is text-only after parsing: no image passages flow to retrieval or reranking, and datasets have a single text ground truth.

## Evidence
| paper | screened | score | key result (verbatim quote, section) |
|---|---|---|---|
| [[arxiv-2611.22509]] | 2026-11-19 | 9 | "Reranking improves these scores to 60.11% and 67.00%, respectively, yet substantial gaps to the candidate-pool oracle remain." (Abstract) |
| [[arxiv-2611.23127]] | 2026-11-19 | 8 | "All models are accurate on clean inputs (92.5%-94.2%) but adverse accuracy falls to 41.3%-59.9%." (Abstract) |
| [[hf-nvidia_Nemotron-3.5-Rerank-1B-BF16]] | 2026-11-28 | 8 | "Benchmark Score: NDCG@10" (model card, Evaluation Dataset) |
| [[arxiv-2612.10866]] | 2026-12-09 | 8 | "Across four backbones on ViDoRe V1 and V2, ReLI remains within 1.24 nDCG@5 points of the uncompressed baseline while delivering 3.4x--38.9x storage compression and 5.0x--36.1x speedups." (Section 1 / Abstract) |
| [[arxiv-2612.21852]] | 2026-12-16 | 8 | "average gains across the tested backbones (+3.81% on GLM and +3.62% on Qwen) indicate broad effectiveness across these backbones (Abstract)" |

## Effort & dependencies
Large: depends on an image-passing pipeline end-to-end (parsing → retrieval → reranking → evaluation).

## Status log
- 2026-12-15 migrated from proposals/*/new-axis.md (4 papers)
- 2026-12-21 added [[arxiv-2612.21852]]
