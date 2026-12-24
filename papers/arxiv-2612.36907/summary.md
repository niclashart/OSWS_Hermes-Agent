# HighwayRAG: Compiling Entity-Mediated Walks into a Passage Graph for Millisecond Multi-Hop Retrieval (arxiv-2612.36907)

**Source:** https://arxiv.org/abs/2612.36907 · **Score:** 7/10 · **Axis:** Retrieval

## Core idea
Entity-mediated Personalized PageRank walks are compiled offline into weighted passage-to-passage edges. Online: dense seeding, few propagation steps, fusion with dense and BM25 candidates.

## Key results (verbatim)
> "Controlled experiments on MuSiQue show a 13.3-fold propagation-module speedup over original-graph PPR with nearly unchanged coverage." (Abstract)

> "HighwayRAG (DG) achieves the highest average answer F1 of 61.83, compared with 60.33 for PropRAG and 59.80 for LinearRAG" (Sec. 5.4)

## Rubric
- A 2: graph retrieval variant
- B 2: MuSiQue, HotpotQA, 2Wiki vs BM25, HippoRAG2, PropRAG, LinearRAG
- C 0: no code link found
- D 2: NER-based index, retrieval on one V100S 32GB; GPT-4o-mini only as shared reader
- E 1: new graph retrieval component

## Relevance for RAG-NIMBF
Retrieval axis, graph retrieval gap; not expressible today.
