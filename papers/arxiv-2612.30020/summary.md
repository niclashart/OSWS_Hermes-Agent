# KNIT: Recovering the Passage That Top-k Truncation Cuts

https://arxiv.org/abs/2612.30020

## Core idea
Training-free layer that picks the top-k as a set: a once-built passage entity graph adds links to the pipeline relevance scores, a graph stage selects 2k passages, one LLM call keeps k.

## Results (quotes)
> "KNIT raises it on all 25 pipeline-corpus pairs, significantly on 23. On the three Wikipedia corpora, the average gain is 10.6 to 13.7 points." (Abstract)

> "The reading stage is one call of an LLM, Qwen2.5-32B-Instruct." (Sec. 2.2)

> "a 72B reader answers significantly more questions from KNIT’s passages on 13 of the 15 Wikipedia pairs." (Abstract)

## Rubric: 7/10
- A 2: clear new set-level selection technique after retrieval
- B 2: five corpora, five published pipelines, named baselines
- C 0: no code or weights linked
- D 2: Qwen2.5-14B extraction and 32B selection, open weights, quantised/Ollama
- E 1: needs a new graph selection component

## Affected axis
Retrieval. Not expressible: needs an entity/proposition graph and set selection (gap `graph-retrieval`).
