# New-axis proposal — arXiv:2611.28638

**Paper:** "Make Position Uninformative: Exchangeable Self-Distillation Flattens the Lost-in-the-Middle Curve" (arXiv:2611.28638) — vault note [[arxiv-2611.28638]], screened 2026-11-24, score 8/10.

## What the paper shows
ExSD trains a small LoRA adapter on shuffled contexts so the reader ignores evidence position, removing the lost-in-the-middle U-curve without gold answers (~2.3k examples). Quote (Abstract): "On six models from 1.5B to 32B parameters, ExSD raises both average and worst-position accuracy against the frozen model, including on a held-out test split."

## Why not expressible in RAG-NIMBF today
The technique is a training loop over the generator. RAG-NIMBF supports only inference-time generator settings (`llm_models`, temperature, etc.); trained/LoRA-adapted readers are explicitly listed as not expressible ("fine-tuned or trained retrievers" gap). Position-bias measurement (accuracy vs. evidence position) is also not among the custom metrics.

## What RAG-NIMBF would need
- Support for adapted generator weights (`ollama:` with a LoRA/modelfile, or a `huggingface:` causal-LM provider with adapter path).
- A custom metric grouping answers by evidence position (first/middle/last context doc) to reproduce the U-curve and measure flattening.

## Estimated effort
Medium: LoRA-capable generator provider ~2–3 days; position-stratified reporting ~2 days. Training itself is out of benchmark scope (one-off preprocessing).
