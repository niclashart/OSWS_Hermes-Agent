# Title Anchors Help, Tested Co-occurrence Edges Do Not: A Component Analysis of LLM-Free Entity Graphs on Wikipedia Multi-Hop Benchmarks (arxiv-2612.36692)

**Source:** https://arxiv.org/abs/2612.36692 · **Score:** 9/10 · **Axis:** Retrieval

## Core idea
Component analysis of an LLM-free passage-entity graph (spaCy NER) walked with PPR from dense seeds. Title anchoring helps; entity-entity co-occurrence edges do not; no transfer to untitled news.

## Key results (verbatim)
> "The walk raised macro Recall@5 from 70.3 to 80.4 (+10.08 points, 95% CI [9.23, 10.92]), with gains on every dataset" (Abstract)

> "With a 7B open reader, exact match rose from 34.2 to 40.6." (Abstract)

> "On news, the walk changed Recall@5 by -3.32 points and BM25 was strongest." (Abstract)

## Rubric
- A 2: LLM-free graph retrieval
- B 2: 2WikiMultiHopQA, HotpotQA, MuSiQue, MultiHop-RAG vs dense, dense-BM25 hybrid, LinearRAG
- C 2: replication package with code at doi.org/10.5281/zenodo.25393005, CC-BY-4.0
- D 2: spaCy + BGE-base on CPU, 7B reader
- E 1: new graph retrieval component

## Relevance for RAG-NIMBF
Retrieval axis, graph retrieval gap; not expressible today.
