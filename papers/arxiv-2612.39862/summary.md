# DevMem: An Efficient On-Device Personal Memory System for Smartphones

https://arxiv.org/abs/2612.39862

## Core idea
DevMem keeps a lexical index over all screen records but pre-encodes only representative "anchor" passages per interaction trace, linked to related records. At query time it encodes further candidates on demand within a budget, fuses by retrieval origin (RRF variant) and selects complementary evidence.

## Key results
> "DevMem performs best on both answering and retrieval, exceeding A-Mem, the strongest baseline, by 7.50 percentage points in answer accuracy and 6.80 points in Recall@10." (Sec. 5.3.1)

> "reducing the computational cost of memory construction by 89.6% and storage requirements by 71.0% compared with conventional full-encoding retrieval." (Abstract)

## Rubric: 7/10
- A=2: new technique (selective indexing with on-demand encoding)
- B=2: FingerTip-20K (public) plus a self-collected dataset, named baselines (A-Mem, LinearRAG, HybridRAG, ...)
- C=0: no code link found in the paper
- D=2: Qwen3.5-4B answerer, INT8 BGE-small encoder, runs on phones
- E=1: needs a new retrieval/indexing component

## Affected axis
New-Techniques (selective / lazy indexing; related to gap `conversational-memory`).
