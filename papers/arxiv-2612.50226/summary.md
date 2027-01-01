# When Memory Misleads: Learning Task-Conditioned Applicability for Reliable Conversational Memory

arXiv: https://arxiv.org/abs/2612.50226

## Core idea
TCAL adds a branch at an intermediate layer of a frozen reranker that classifies whether a retrieved memory applies to the current task, then filters or tags it.

## Results (verbatim)
> "TCAL cuts Qwen3.5-27B BenchPreS misuse from 76.5% to 2.8% while lifting appropriate application to 83.6%." (Abstract)

> "It improves the four-benchmark average over the strongest competing filter by 7.39 points on Qwen and 3.80 on Mistral-Nemo-12B at +11.6 ms overhead" (Abstract)

## Score 8/10
- A 2: applicability filtering of memory is new.
- B 2: four public benchmarks, seven baselines.
- C 1: MIT code (github.com/Beichen-Hg/TCAL); released weights not confirmed.
- D 2: reranker trunk plus a small branch.
- E 1: needs a new filter component.

## Axis
New-Techniques. Not expressible: no conversational memory support (gap `conversational-memory`).
