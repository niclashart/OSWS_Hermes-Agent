# New-axis proposal — arXiv:2611.27410

**Paper:** "Detecting Word-Substitution Poisoning of a RAG Knowledge Base with Relative Entropy and Runtime Verification" (arXiv:2611.27410) — vault note [[arxiv-2611.27410]], screened 2026-11-24, score 8/10.

## What the paper shows
Stealth synonym-substitution poisoning of RAG corpora is detected with a relative-entropy log-ratio filter (AUROC 0.95) plus a runtime monitor against trusted sources. Quote (Abstract): "poisoning lowers judged answer correctness from 0.714 to 0.555" and "when it may add the trusted MITRE entry as a source, correctness rises to 0.786."

## Why not expressible in RAG-NIMBF today
RAG-NIMBF has no robustness/security axis: no way to poison a corpus at ingestion, no guardrail component in the retrieval path, and no robustness metric (accuracy under attack vs. clean). "Not expressible" list covers neither.

## What RAG-NIMBF would need
- Config key `corpus_attack: none | synonym_substitution | <plugin>` that perturbs the corpus deterministically before indexing (with a seed and attack-rate parameter).
- A guardrail stage between retrieval and generation (`retrieval_filter: none | entropy_filter | trusted_source_check`) as a pluggable component.
- A custom metric pair: clean accuracy vs. attacked accuracy (robustness delta).

## Estimated effort
Medium (~1 week): attack plugin + filter hook are extensions of the existing ingestion/adapter interfaces; the robustness metric reuses custom metrics.
