# SEISMOS: A Statistical Signal Detection Framework for Semantic Chunking (arxiv-2612.17483)

arXiv: https://arxiv.org/abs/2612.17483 · Code: https://github.com/SEISMOS-sc/SEISMOS-sc (MIT) · Project page: https://seismos-sc.github.io/

## Core idea
Treats semantic chunking as statistical signal detection: consecutive sentence-embedding cosine similarities are modelled as a document-level signal, and chunk boundaries are placed where a variance-normalized discrete Laplacian detector finds significant semantic valleys (null hypothesis: no semantic transition). This accounts for the lag-1 autocorrelation the authors observe, avoiding global similarity thresholds. LLM-free, one fixed configuration across corpora.

## Results
> "On five BEIR benchmarks, SEISMOS consistently improves over fixed-length, recursive, and production semantic chunking baselines under one fixed configuration, and transfers without retuning to a held-out TREC-COVID corpus." (Abstract)
> "in end-to-end RAG on LongBench it retrieves better-ranked evidence and yields more faithful answers at 15-23x lower preprocessing cost than production semantic chunkers" (Abstract)
> "SEISMOS preprocesses 15–23 $\times$ faster than LangChain and LlamaIndex" (App. E.5)

## Rubric score: 10/10
- A 2 — clear new option for the Chunking axis (statistical boundary detection, not percentile/global-threshold semantic chunking).
- B 2 — five BEIR benchmarks + TREC-COVID transfer + DAPR/ConTEB/MIRACL, four encoders, multiple strong baselines, ablations.
- C 2 — code released under MIT license (verified via GitHub API).
- D 2 — LLM-free, embedding-based; runs on CPU/small GPU.
- E 2 — pluggable as a new chunking strategy value (`semantic` variant / new `chunking_strategies` entry).

## Affected axis
Chunking (`chunking_strategies`, `semantic_breakpoint_type`/`amount`)

## Relevance for RAG-NIMBF
Direct benchmark candidate: add SEISMOS as a chunking strategy and compare against `recursive`, `token`, and existing `semantic` (percentile) values on BEIR/LongBench datasets. Weekly fit check: expressible.
