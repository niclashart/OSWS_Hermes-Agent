id: hf-UKPLab_RDR-8B
title: "UKPLab/RDR-8B (Recursive Dense Retrieval, 8B embedder, apache-2.0)"
score: 9
date: 2026-12-19
source: https://huggingface.co/UKPLab/RDR-8B
---

# RDR-8B (Recursive Dense Retrieval) — Score 9/10

## Model card facts
- 8B params (fine-tune of Qwen/Qwen3-Embedding-8B), Apache-2.0, sentence-transformers loadable, 4,096-dim embeddings, queries 4,096 / passages 2,048 tokens.
- One encoder for single-hop (recovery instruction) and multi-hop (continuation instruction) retrieval; recursive tree search RDR(4,3) over a fixed index with global readout. ~16 GB BF16; tree states need ≥40 GB GPU (paper's batch settings used 80 GB A100s).

## Reported numbers (verbatim, from model card quoting paper tables)
Multi-hop Recall@5 (paper, Table 1): "RDR-8B, tree RDR(4, 3) | 80.14 | 25.28 | 37.78 | 77.41" vs "Qwen3-Embedding-8B (initialization) | 63.16 | 14.70 | 26.79 | 67.80" (MuSiQue / BrowseComp-Plus / FanOutQA / FRAMES).

Single-hop nDCG@10 (paper, Table 2): "RDR-8B, recovery tree RDR(4, 3) ... Avg. 59.34" vs "Qwen3-Embedding-8B ... Avg. 55.79" (BRIGHT / NanoBEIR / ToolRet / CoIR / TopiOCQA avg; root-only RDR 56.83).

Agent experiment (not in paper): "DeepSeek V4.1 Flash ... answers 85.18% of the questions with RDR-8B as its dense search tool and 81.93% with Qwen3-Embedding-8B" on BrowseComp-Plus; level with BM25 added (88.80% vs 88.19%).

## Rubric score: 9/10
- A 2 — beats Qwen3-Embedding-8B (default-class model) on both settings; clear new capability (multi-hop via encoder-only tree).
- B 2 — 8+ benchmarks, official evaluators, root-vs-tree ablations.
- C 2 — Apache-2.0 weights, open UKPLab code (`pip install git+.../RecursiveDenseRetrieval`).
- D 1 — 16 GB BF16 OK, but full tree search needs ≥40 GB VRAM; root-only fits smaller GPUs.
- E 1 — tree search requires the `rdr` package (new retrieval provider); root-only is plain `SentenceTransformer` slot-ready.

## Ready-to-use slot
`embedding_models: huggingface:UKPLab/RDR-8B` (root/single-hop mode; no `mteb` link on card).

## Fit-check hook
Expressible as one-axis embedder swap (root-only) — hypothesis must reflect that root-only single-hop gain is modest (+1.04 avg nDCG over Qwen3-8B). Full tree mode = gap candidate (recursive dense retrieval provider).
