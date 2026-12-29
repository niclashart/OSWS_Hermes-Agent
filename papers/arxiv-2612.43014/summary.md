# Small Vectors, Lost Meaning: Why Embedding Compression Reverses Fine-Grained Decisions that Benchmarks Miss

https://arxiv.org/abs/2612.43014

## Core idea
Truncation and quantization of embeddings barely move benchmark scores but flip many fine-grained decisions (negation, exclusion, numbers). Flips are predictable from full-precision vectors; shallow int8 rescoring removes most of the loss.

## Key results
- "Binary codes keep 97% of benchmark performance yet reverse (flip) 30% of query–document negation decisions, against at most 7% on controls" (Abstract)
- "Binary codes change the retrieved passage for about half of the questions and the LLM’s answer for one in eight, yet overall answer accuracy is unchanged." (Sec. 4.3)
- "int8 rescoring of the binary candidates restores it." (Sec. 4.3)

## Score 7/10
- A 2: new evaluation measure (flip rate) and compression options
- B 2: multiple datasets (NevIR, CondaQA, ExcluIR, SciFact), 8 open and 2 commercial encoders, same-metric controls and benchmarks
- C 0: release of test sets and tool announced, no link found
- D 2: open encoders from 110M parameters
- E 1: needs quantization backend and flip-rate metric

## Affected axis
Vector-Store. Not expressible: no config key for embedding quantization, truncation or rescoring; flip rate is not a metric.
