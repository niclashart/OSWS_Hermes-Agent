# GovernRAG: Governance of Retrieval and Response Generation (arXiv 2612.02208)

## Core idea
A governance layer for deployed RAG: a Knowledge-Scope Contract freezes an approved snapshot of documents/chunks/index settings and blocks inference on mismatch until human re-approval; a Grounding Contract checks evidence sufficiency and claim grounding, with one repair attempt and otherwise abstention.

## Key results
> "Each unrestricted configuration (dense and hybrid) returned 9 out-of-scope chunks among 50 retrieved results and crossed the approved boundary in 6 of 10 live queries. No out-of-scope chunks were observed for human-scoped retrieval or GovernRAG." (Evaluation)

> "The heuristic verifier abstained on 4 of 8 answerable queries, reducing task success to 50.0%." (Evaluation) — verifier quality is the main limitation.

## Rubric score: 8/10
A 2 — deployment governance (scope + grounding contracts) is a new RAG technique. B 2 — poisoned-knowledge and live-query pilot with per-configuration baselines; small n but concrete failure coverage. C 1 — license not stated in abstract. D 2 — LLM-judge based, feasible. E 1 — scope-restricted retrieval + grounding-gated abstention not expressible as a single NIMBF axis value.

## Affected axis
New-Techniques (governance); Prompting (`abstain_strict` partial match).

## Relevance for RAG-NIMBF
Not expressible: corpus snapshot restriction and claim-grounding verification need new components. The abstention contract partially maps to `abstain_strict` prompting.
