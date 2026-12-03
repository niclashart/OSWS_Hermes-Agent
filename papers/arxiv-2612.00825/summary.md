# How Does Soft Context Compression Adapt to New Knowledge? Test-Time Refinement on Top of Supervised Training (arXiv 2612.00825)

## Core idea
Evaluates soft context compressors (PISCO, xRAG, ICAE) on knowledge updates, new events, and unfamiliar sources; proposes test-time refinement — a few gradient steps on each passage's stored vectors using the generator's reconstruction loss, no labels, no generator updates.

## Key results
> "the published PISCO trails its raw-passage reader by 22–28 percentage points, while xRAG shows gaps exceeding 50 points." (Abstract)

> "applying refinement to the published PISCO, xRAG, and ICAE recovers 17–57% of the gap on every new-information test set." (Abstract)

> "refinement adds a further 2.1–6.8 points at every training scale; training on 1k new-data questions and refining matches training on 5–10k." (Abstract)

## Rubric score: 7/10
A 2 — compression robustness analysis + test-time refinement, new technique. B 2 — three compressor families, three new-information settings, controlled training-scale comparisons. C 1 — code released per paper (rel., "We rel[ease]"), license to verify. D 2 — small compressors + 7B readers, consumer GPU. E 1 — soft compression not a NIMBF axis.

## Affected axis
New-Techniques (soft context compression + test-time refinement).

## Relevance for RAG-NIMBF
Not expressible: compressed-vector context representation and per-query gradient refinement need entirely new components.
