# GainRank: Marginal-Gain Reranking for Deep-Research Agents

arXiv: https://arxiv.org/abs/2612.49492

## Core idea
A cross-encoder (fine-tuned Qwen3-Reranker-0.6B) scores candidates by relevance times novelty, given the documents a search agent has already visited.

## Results (verbatim)
> "Across four first-stage retrievers with Tongyi, GainRank improves answer accuracy over no reranking by an average of 7.0 percentage points on InfoSeek-Eval and 8.0 points on BrowseComp-Plus, while reducing agent steps on both benchmarks." (Abstract)

> "training on gain rather than relevance labels from the same labelling model improves accuracy by 4.9 points" (Sec. 1)

## Score 7/10
- A 2: history-aware marginal-gain reranking is new.
- B 2: InfoSeek-Eval and BrowseComp-Plus against relevance rerankers.
- C 0: "Code and model will be released."
- D 2: 0.6B cross-encoder.
- E 1: needs a reranker that receives visit history.

## Axis
Reranking. Not expressible: `reranker_model` scores query and passage only.
