# Detecting Contextual Hallucinations by Pooling and Probing Attention-Head Outputs

https://arxiv.org/abs/2612.34434

## Core idea
HeadAxis pools each attention head's current-value contributions over the generated tokens and trains a linear probe to separate supported from hallucinated responses.

## Key results
> "Across four RAG hallucination benchmarks and three model families, HeadAxis performs strongly against existing white-box detectors, including both headwise probing and response-pooling baselines." (Sec. Conclusion)

> "Detectors retain predictive performance when transferred to unseen datasets" (Sec. Conclusion)

## Rubric: 7/10
- A 2: new hallucination-detection method for evaluation
- B 2: four RAG hallucination benchmarks vs white-box detectors
- C 1: github.com/DFKI-NLP/headaxis, no license
- D 2: 7B–8B class models
- E 0: needs generator internals

## Affected axis
Evaluation. Not expressible: no white-box grounding metric (gap `grounding-abstention-metrics`).
