# Faithful but Wrong: Romanized Code-Mixed Queries Break Retrieval While Faithfulness Metrics Barely Move

arXiv: https://arxiv.org/abs/2612.23682 · Score: 9/10 · 2026-12-15

## Core idea
Romanized code-mixed queries (e.g. Telugu typed in Latin script with English words mixed in) severely degrade RAG retrieval, but the standard faithfulness metrics a production system monitors barely notice: the generator receives topically plausible passages without the answer, writes a grounded-looking answer, and scores well except on truth. The paper builds a fully human-validated 421-query testbed (Tamil/Telugu/Hindi, native/romanized/English forms, native-script corpus) and shows a correctness–faithfulness decoupling with a formal sensitivity ratio ρ.

## Key results (verbatim quotes)
> "romanizing a query costs more than asking it in a different language altogether: against the strongest retriever tested, English queries beat romanized ones by +0.1426 nDCG@10 (p = 4.4×10⁻¹⁷), and the pattern holds in all 9 language-by-encoder cells" (Abstract)

> "correctness falls 21.6 pp — but the metrics a production system watches barely move. Lexical groundedness does not change at all (-1.0 pp, p = 8.2×10⁻¹); under two entailment models faithfulness falls 4.2 and 6.6 pp, making it 5.2× and 3.3× less sensitive than correctness to the same intervention" (Abstract)

> "correctness collapses from 68.5% to 2.3% depending on whether the answer is present in the retrieved context at all, while groundedness moves only from 79.9% to 71.3%" (Abstract)

> "rank fusion over a query, its rule-based transliteration and an LLM rewrite closes 34.4% of it" (Abstract)

## Rubric
A 2 · B 2 · C 1 · D 2 · E 2 — A=2: evaluation-axis finding (metric insensitivity) + a retrieval mitigation (rank fusion over query variants); B=2: human-validated testbed, 9 cells, significance tests; C=1: paper mentions testbed but no clear code/license statement found; D=2: encoders are consumer-GPU scale; E=2: diagnosable via custom metrics (answer-present-in-context) and the fusion mitigation via multi-query retrieval.

## Relevance for RAG-NIMBF
Evaluation axis: motivates a "context-answer support" custom metric (answer present in retrieved context) beyond RAGAS faithfulness — implementable via `custom_metrics`/`custom_retrieval_metrics_mode: gold_doc`. Mitigation (rank fusion over transliteration/LLM-rewrite variants) needs multi-query fusion, not expressible today (hybrid/multi-query fusion = new axis).

## Status log
- 2026-12-16 screened
