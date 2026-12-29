# The Shape of Robustness: Understanding and Mitigating Corpus Poisoning Through Embedding Geometry

https://arxiv.org/abs/2612.42831

## Core idea
Links corpus-poisoning susceptibility of 40 retrievers to embedding geometry (intrinsic dimensionality, uniformity, hubness). HEART is a contrastive fine-tuning defense, evaluated with the PoisonTEB suite.

## Key results
- "we comprehensively study 40 retrievers, finding that robust embedding spaces typically exhibit low intrinsic dimensionality, high uniformity, and low hubness." (Abstract)
- "we find HEART cuts attack success by over 70%." (Sec. IX-B, additional black-box attacks)
- GDPR case study, adversarial response rate: E5-base 54.3%, with HEART 18.6% (table values, Table II, Sec. IX-C)

## Score 7/10
- A 2: new robustness evaluation and defense
- B 2: 12 datasets, 40 retrievers, named defense baselines
- C 0: linked repository only says code is coming soon
- D 2: embedding models run on consumer GPU
- E 1: benchmarking needs a new poisoning-attack component; HEART itself needs a training run

## Affected axis
New-Techniques. Not expressible: no attack injection or attack-success metric.
