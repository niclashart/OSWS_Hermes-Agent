# New-axis proposal — arXiv:2612.02208

**Paper:** "GovernRAG: Governance of Retrieval and Response Generation" — vault note [[arxiv-2612.02208]], screened 2026-12-06, score 8/10.

## What the paper shows
A governance layer: a Knowledge-Scope Contract freezes an approved snapshot of documents/chunks/index settings and blocks inference on mismatch; a Grounding Contract checks evidence sufficiency and claim grounding with one repair attempt, else abstention. Quote (Evaluation): "Each unrestricted configuration (dense and hybrid) returned 9 out-of-scope chunks among 50 retrieved results and crossed the approved boundary in 6 of 10 live queries. No out-of-scope chunks were observed for human-scoped retrieval or GovernRAG."

## Why not expressible in RAG-NIMBF today
No scope/approval concept for the index, no grounding gate before answering, no measured out-of-scope-leakage or abstention-correctness metric (refusal detection exists but is not contract-driven).

## What RAG-NIMBF would need
- Config keys `knowledge_scope_contract: <path>` (frozen snapshot hash checked at query time) and `grounding_contract: <bool>` (sufficiency + grounding check, one repair, abstain); metrics `out_of_scope_leakage`, `abstention_accuracy`; a scope-violation evaluation set.

## Estimated effort
Medium (~1 week): snapshot pinning is configuration work; the grounding gate is one LLM-judge stage reusing existing providers.
