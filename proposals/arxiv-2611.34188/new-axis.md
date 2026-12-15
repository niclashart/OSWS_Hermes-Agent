# New-axis proposal — arXiv:2611.34188

**Paper:** "MINE: A Training-Free Defense against Indirect Prompt Injection via Mutual Information and Embedding Variance" (arXiv:2611.34188) — vault note [[arxiv-2611.34188]], screened 2026-11-26, score 7/10.

## What the paper shows
Training-free prompt-injection defense that maximizes query–passage relevance (mutual information / embedding variance) instead of detecting attacks; doubles as a query-conditioned reranker; introduces LC-Inj-SQuAD (~4,032 words/context). Quote (Abstract): "Across all four, MINE achieves the best accuracy–security trade-off among training-free defenses. It is also the only defense that stays usable against a fully adaptive attacker, generalizes to agent tool-call injection, and achieves the lowest inference latency on long contexts."

## Why not expressible in RAG-NIMBF today
RAG-NIMBF has no security axis: no injection corpus/attack injection at dataset level, no guardrail component in the retrieval→generation path, and no joint accuracy+security metric. Its embedding-variance scoring could reuse the HF embedder plumbing, but as a filter stage, not a reranker slot.

## What RAG-NIMBF would need
- Guardrail stage config: `retrieval_filter: none | relevance_mi | embedding_variance` between retrieval and prompt assembly.
- Injection benchmark datasets (LC-Inj-SQuAD and peers) via `hf-generic`/`jsonl` adapters plus an attack-success custom metric alongside task accuracy.

## Estimated effort
Medium (~1 week): filter hook + metric; datasets loadable. Overlaps with the robustness axis proposed in [[arxiv-2611.27410]] — one shared guardrail component could serve both.
