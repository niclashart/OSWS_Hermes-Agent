# New-axis proposal — arXiv:2612.00868

**Paper:** "Instinct-Reranker: From Ranking to Decisions in Retrieval" — vault note [[arxiv-2612.00868]], screened 2026-12-05, score 7/10.

## What the paper shows
Pointwise rerankers (0.8B/2B/4B) trained for stable score levels across retrains, so P(yes) works as both a ranking score and a decision threshold (keep/discard, answer triggering, budget constraints) in one forward pass. All three models on Hugging Face.

## Why not expressible in RAG-NIMBF today
Not loadable as a sentence-transformers `CrossEncoder` (transformers text-generation scoring with task-instruction prompts); the decision-threshold truncation of context has no config key.

## What RAG-NIMBF would need
- New reranker provider `pointwise_decision` (instruction-conditioned P(yes) scoring); config keys `reranker_decision_threshold` (keep/discard) and `reranker_answer_trigger` (abstain when max P(yes) < threshold). Ranking behaviour alone is reusable via the provider.

## Estimated effort
Medium (~4–6 days): provider class with prompt handling + threshold logic in the retrieval pipeline.
