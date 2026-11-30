# New-axis proposal — arXiv:2611.33428

**Paper:** "When the Knowledge Runs Out: A Part-Level Pilot Evaluation of How Language Models Handle Partially Covered Questions" (arXiv:2611.33428) — vault note [[arxiv-2611.33428]], screened 2026-11-27, score 8/10.

## What the paper shows
Part-level evaluation of multi-part questions with partially covering context. Quote (Abstract): "Without an explicit instruction to stay within the material, both models fill most gaps from their own knowledge (unsupported-claim rates of 0.71 and 0.90). One added sentence instructing them to answer only from the material brings these rates to 0.00 and 0.06." Boundary accuracy improves .54 → .99 (claude-haiku-4-5) and .44 → .87 (llama3.1:8b).

## Why partially expressible / what is missing
The grounded-vs-default manipulation maps to existing prompt templates: `abstain_strict` vs. `concise` — a config-only A/B today. What is NOT expressible: per-part verdict metrics (unsupported-claim rate, answer_plus_claim, boundary accuracy) require a part-annotated dataset and a part-level LLM judge; RAGAS faithfulness penalises correct withholding and cannot produce them.

## What RAG-NIMBF would need
- A dataset adapter field for part annotations (`dataset_part_field`) and a custom metric plugin `part_level_grounding` (judge per part: supported / unsupported_claim / answer_plus_claim / abstain_correct, …) reporting per-type rates.
- Optionally a ready-made config experiment on the expressible half: `prompt_templates: [concise, abstain_strict]` vs. unsupported-claim rate once the metric exists.

## Estimated effort
Medium (~4–5 days): one custom metric class + part-field plumbing in the dataset adapters; judge prompt reuses the eval-critic LLM. Paper's dataset/code are CC BY, llama3.1:8b-runnable.
