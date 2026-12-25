# When Retrieval Becomes Authority: Measuring and Mitigating Epistemic Drift in Retrieval-Augmented Generation

https://arxiv.org/abs/2612.34833

## Core idea
Defines retrieval-induced epistemic drift: unreliable retrieved content becomes the model's own conclusion. Shielded RAG is one system instruction to attribute claims and check them against established consensus. The authors call the results preliminary.

## Key results
> "contaminated retrieval lowers factuality (0.84 to 0.55) and pushes 46 of 90 answers into false balance or endorsement" (Sec. Abstract)

> "It removes all high-endorsement outputs (46/90 to 0/90) and recovers most of the lost factuality (0.77), but slightly lowers factuality on the system that resisted contamination." (Sec. Abstract)

## Rubric: 7/10
- A 2: new prompt instruction
- B 1: 30 Italian questions, three commercial assistants, no multi-dataset test
- C 0: release announced, no link in the source
- D 2: prompt only
- E 2: addable as `prompt_template`

## Affected axis
Prompting. Partly: a new `prompt_template` value would be needed (not among the supported ones); poisoned-corpus testing is gap `robustness-poisoning`.
