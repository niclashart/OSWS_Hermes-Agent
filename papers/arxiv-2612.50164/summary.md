# Bool-SPLADE: Expanding the Logical Expressivity of Learned Sparse Retrieval

arXiv: https://arxiv.org/abs/2612.50164

## Core idea
A small query-side parser on a frozen learned-sparse index splits a query into AND/OR/NOT slots, scores each requirement with a soft conjunction and takes the max over OR branches.

## Results (verbatim)
> "On LIMIT+ across nine frozen backbones (66M-8B), structured execution of the same parse lifts all 9/9 backbones (mean nDCG@10 $0.434 \to 0.475$, vs. corpus-aligned flat BIO $0.434$)" (Abstract)

> "Bool-SPLADE adds 4.3–4.5 ms p50 over flat LSR" (Sec. 4)

## Score 7/10
- A 2: Boolean scoring is a new retrieval option.
- B 2: LIMIT+, X-BENCH, ExcluIR-90K; BIO and regex baselines.
- C 0: code and checkpoints only announced.
- D 2: frozen encoders 66M-8B, parser 1.27M-1.91M parameters.
- E 1: needs a sparse-retrieval component.

## Axis
Retrieval. Not expressible: `retrieval_strategy` offers similarity, mmr, hybrid (BM25 + dense) only.
