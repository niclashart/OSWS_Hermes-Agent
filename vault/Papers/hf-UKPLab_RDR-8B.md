id: hf-UKPLab_RDR-8B
title: "UKPLab/RDR-8B (Recursive Dense Retrieval, 8B embedder, apache-2.0)"
authors: [Justus-Jonas Erker, et al. (UKP TU Darmstadt)]
year: 2026
score: 9
rubric: {A: 2, B: 2, C: 2, D: 1, E: 1}
axis: [Embedding]
status: fit
gap: query-decomposition
screened: 2026-12-19
source: https://huggingface.co/UKPLab/RDR-8B
paper: https://arxiv.org/abs/2612.18472
summary: https://github.com/niclashart/OSWS_Hermes-Agent/blob/main/papers/hf-UKPLab_RDR-8B/summary.md
tags: [rag-radar, Embedding]
---
# UKPLab/RDR-8B — Recursive Dense Retrieval

**Axis:** [[Embedding]] · **Score:** 9/10 · [HF model card](https://huggingface.co/UKPLab/RDR-8B) · [arXiv](https://arxiv.org/abs/2612.18472)

## Core idea
Instruction-conditioned 8B embedder (fine-tune of Qwen3-Embedding-8B) that maps retrieval goal + documents observed so far to the next dense query. Repeated encoding against one fixed index builds a retrieval tree; a global readout ranks candidates across all tree states. With recovery instruction it refines single-hop queries; with continuation instruction it follows multi-hop chains. As plain root state it is a regular sentence-transformers model.

## Results
> "RDR-8B, tree RDR(4, 3) | 80.14 | 25.28 | 37.78 | 77.41" vs "Qwen3-Embedding-8B (initialization) | 63.16 | 14.70 | 26.79 | 67.80" — multi-hop Recall@5 on MuSiQue / BrowseComp-Plus / FanOutQA / FRAMES (paper, Table 1).

> "RDR-8B, recovery tree RDR(4, 3) ... Avg. 59.34" vs "Qwen3-Embedding-8B ... Avg. 55.79" — single-hop nDCG@10 across BRIGHT/NanoBEIR/ToolRet/CoIR/TopiOCQA (paper, Table 2).

## Rubric
A 2 · B 2 · C 2 · D 1 · E 1 — A2: beats Qwen3-Embedding-8B (a model RAG-NIMBF users run) on multi-hop + single-hop; B2: 8 benchmarks, official evaluators, ablation (root vs tree); C2: Apache-2.0 weights + UKPLab code; D1: ~16 GB BF16 weights but tree states up to 4,096 tokens need ≥40 GB GPU; E1: recursive tree search needs the `rdr` package (new provider); root-only works via plain `SentenceTransformer` but loses most of the gain.

## Relevance for RAG-NIMBF
Slot-ready as `embedding_models: huggingface:UKPLab/RDR-8B` (root/single-hop mode) — but the headline multi-hop gains require the recursive tree search, which needs a new retrieval provider (fits `retrieval_multihop` axis conceptually, different mechanism). Weekly fit check: compare root-only vs current default embedder; tree mode = gap candidate.

## Status log
- 2026-12-19 screened

- 2026-12-21 fit → [[query-decomposition]]
