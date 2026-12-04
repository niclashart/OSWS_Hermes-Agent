# PharmkGPT: A KG Enhanced RAG Framework for Reliable Biomedical Question Answering

arXiv:2612.05509 · Score 8/10 · Axis: New-Techniques (knowledge-graph RAG)

## Core idea
Domain-specific knowledge graphs built from 284,698 PubMed abstracts (61,356 entities, 1.42M relationships) drive retrieval for biomedical QA; evaluation against an expert-reviewed 1,045-question benchmark and PubMedQA PQA-L.

## Results (verbatim quotes)
> "PharmkGPT achieved 95.62% accuracy, exceeding the strongest evaluated RAG baseline, HippoRAG2 (88.38%), by 7.23 percentage points and the best locally deployed LLM, Gemma3-27B (81.91%), by 13.70 percentage points." (Results)
> "Exact-source Recall@10 reached 97.13%." (Results)
> "PharmkGPT-retrieved evidence increased accuracy from 14.4% under closed-book generation to 54.0% using the same generator" (PubMedQA PQA-L, Results)

## Rubric
A 2 · B 2 · C 1 · D 2 · E 1 — KG-enhanced retrieval is the known graph-RAG gap; strong baselines (HippoRAG2, local LLM); no code/license stated; KG construction is offline and LLM runs local (Gemma3-27B); needs a new retrieval component.

## Relevance for RAG-NIMBF
Graph RAG / knowledge-graph retrieval is listed as not expressible today. A new axis value (e.g. `retrieval_strategy: kg`) plus a KG-index adapter would be required. Vault: [[New-Techniques]].

## Status log
- 2026-12-04 screened
