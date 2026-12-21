---
gap: robustness-poisoning
title: "Robustness axis: corpus poisoning / injection attacks and guardrail defenses"
axis: New-Techniques
status: open
papers: 9
effort: M
first_seen: 2026-11-05
updated: 2026-12-21
tags: [rag-radar, gap, New-Techniques]
---
# Gap: Robustness axis: corpus poisoning / injection attacks and guardrail defenses

**Axis:** [[New-Techniques]] · **Papers:** 9 · **Effort:** M · **Status:** open

## What RAG-NIMBF would need
- Corpus perturbation before indexing: `corpus_poisoning` / `corpus_attack: none | synonym_substitution | <strategy>` (seed, attack rate), probe-string injection, mixed poisoning, black-box injection into a parallel poisoned store, conflicting-knowledge corpora
- Precomputed-vector ingestion (`ingestion_method: precomputed` + trust flags) with tamper injection and quantisation-code verification
- Guardrail stage between retrieval and generation: `retrieval_filter: none | entropy_filter | relevance_mi | embedding_variance | trusted_source_check`, multi-stage defense chain (ShieldRAG), conflict detection at ingestion / retrieval with adaptive (score-cliff) top-k
- Metrics: attack success rate, answer-hijack rate, probe-outranks-relevant rank gap, semantic divergence, conflict-detection F1, per-defense cost
- Injection benchmark datasets via `hf-generic` / `jsonl`; GraphRAG injection needs [[graph-retrieval]]

## Why not expressible today
RAG-NIMBF benchmarks clean corpora only: no dataset option perturbs the corpus, no stage filters retrieved content before the prompt, and no security metric exists.

## Evidence
| paper | screened | score | key result (verbatim quote, section) |
|---|---|---|---|
| [[arxiv-2611.06498]] | 2026-11-05 | 8 | "on a Raspberry Pi 5 running a local language model, such an attack lowers correct answers from 0.75 to 0.39" (Abstract / Sec. 5.5) |
| [[arxiv-2611.22353]] | 2026-11-19 | 8 | "Across five BEIR-style datasets and three popular single-vector retrievers, these strings frequently outscore the retriever's own best judged query-relevant passage (QRP), and often rank first in the full corpus." (Abstract) |
| [[arxiv-2611.27410]] | 2026-11-24 | 8 | "poisoning lowers judged answer correctness from 0.714 to 0.555" (Abstract) |
| [[arxiv-2611.34188]] | 2026-11-26 | 7 | "Across all four, MINE achieves the best accuracy–security trade-off among training-free defenses. It is also the only defense that stays usable against a fully adaptive attacker, generalizes to agent tool-call injection, and achieves the lowest inference latency on long contexts." (Abstract) |
| [[2611.36773]] | 2026-12-01 | 7 | "ShieldRAG achieves competitive robustness against both single-method poisoning attacks and complex mixed poisoning involving multiple attack methods." (Abstract) |
| [[arxiv-2611.41367]] | 2026-12-03 | 8 | "the ingestion-time judge reaches an F1 of 81.2% on FEVER and 95.0% on SICK sentence pairs" (Abstract) |
| [[2612.14246]] | 2026-12-10 | 8 | "BadCarrier elicits a harmless marker from GPT-4o-mini in 52.1-92.9% of answers" (Abstract) |
| [[2612.15364]] | 2026-12-10 | 8 | "DP-RAG achieves a 91.5% mean Attack Success Rate(ASR), 100% top-k retrieval penetration, an average poison retrieval rank of 1.4, and a +202 Elo rating displacement toward compromised outputs." (Abstract) |
| [[arxiv-2612.19806]] | 2026-12-15 | 8 | "Across Mintaka and PopQA, this context raises distractor adoption before any direct contradiction is introduced, and the effect persists across every tested model and language. (Abstract)" |

## Effort & dependencies
Medium (~1 week for attack plugin + filter hook + ASR metric; the full ShieldRAG chain is M–L). Several papers share the poisoned-corpus option, so build it once as a dataset-adapter transform.

## Status log
- 2026-12-15 migrated from proposals/*/new-axis.md (8 papers)
- 2026-12-21 added [[arxiv-2612.19806]]
