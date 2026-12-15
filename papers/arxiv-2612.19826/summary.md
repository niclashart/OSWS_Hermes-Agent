# Similar but Not Asserted: RELEVER, a Benchmark for Relation Evidence Retrieval

**arXiv:** https://arxiv.org/abs/2612.19826 · 2026-12-12 · Stolov, Goldberg, Glickman (EACL 2027) · Code: https://github.com/airbagdeer/Relever · Data: https://huggingface.co/datasets/deer2222/RELEVER · CC-BY 4.0

## Core idea
A benchmark for relation evidence retrieval: given a dynamic entity type, a relation, and an anchor entity, systems must retrieve every paragraph that explicitly asserts the relation, excluding superficially similar distractors (wrong relation, wrong entities, background mentions). 1,100 queries over 1.08M English Wikipedia paragraphs, 2.24M human-validated LLM-judged query-passage pairs.

## Results
> "Evaluating 18 competitive retrievers and 10 rerankers reveals a severe performance ceiling, where the top retriever, ColBERTv2, achieves a Precision@R of only 0.245, while general retrieval leaderboards fail to predict task performance." (Abstract)

## Rubric
A 2 · B 2 · C 2 · D 2 · E 2 — new evaluation/dataset axis value; 28 systems evaluated with human validation; public code + data under CC-BY; corpus is Wikipedia paragraphs (loadable); plug-in as `jsonl-shared`/`hf-generic` dataset adapter.

## Relevance for RAG-NIMBF
Datasets/Evaluation axis: RELEVER can be loaded via `hf-generic` (HF dataset) or `jsonl-shared` with `corpus_path` (1.08M-paragraph corpus + 1,100 queries), scored with `custom_retrieval_metrics_mode: gold_doc` (Precision@R ≈ recall@R with gold passages). Weekly fit-check candidate.

## Status log
- 2026-12-15 screened (score 8, relevant)
