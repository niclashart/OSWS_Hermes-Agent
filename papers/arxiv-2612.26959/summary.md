# Alambic: Open Medical Rerankers

Source: https://arxiv.org/abs/2612.26959 (v1, 2026-12-16, CC BY 4.0). Weights: Apache 2.0 (HuggingFace).

## Core idea
Three open biomedical rerankers (68M / 120M / 310M params) distilled from Qwen3-Reranker-4B on 257k training lists. Small enough to run on CPU — targets hospitals that must keep patient data on site. Gains come from synthetic contrastive queries, a tuned recipe, and a stronger 8B teacher used only on the 35% of queries requiring reasoning; early exits let the delivered models drop layers (M at layer 16/22, L at 21/28) with no quality loss.

## Key results (verbatim)
- "the 120 M model outscores rerankers five to twelve times larger (43.6 against 41.5 for Qwen3-Reranker-0.6B on the HAKARI medical leaderboard)" (Abstract)
- "the 310 M model retains 93 % of the quality of its 4 B teacher with thirteen times fewer parameters, and matches it on clinical-trial retrieval" (Abstract)
- "the two larger models are also 22 to 39 % faster than the Ettin rerankers of their class, and all three stay within 0.03 nDCG@10 of them outside the biomedical domain" (Abstract)
- Ensemble analysis: "the gain of an ensemble is predicted by the performance gap and the score correlation of its two members (R^2 = 0.80–0.89)" (Abstract)

## Rubric
A 2 · B 2 · C 2 · D 2 · E 2 — clear reranker option beating Qwen3-Reranker-0.6B (a model RAG-NIMBF users run) at 1/5 the size; 4 benchmarks + HAKARI + 27-reranker comparison; Apache 2.0 weights; runs on CPU; sentence-transformers cross-encoder → direct `reranker_models` value. Domain is biomedical but nDCG within 0.03 of Ettin outside the domain, so general use is defensible.

## Affected axis
Reranking — new axis value: `reranker_models: huggingface:<alambic-model-id>` (CrossEncoder-loadable).

## Relevance for RAG-NIMBF
Ready-to-use reranker slot candidate. Weekly fit check: compare against current default (e.g. `huggingface:BAAI/bge-reranker-v2-m3`) with one axis changed.
