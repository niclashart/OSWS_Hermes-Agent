# New-axis proposal — arXiv:2611.27350

**Paper:** "GRACE: Controlled Evidence Interventions for Diagnosing and Improving Knowledge Integration in GraphRAG" (arXiv:2611.27350) — vault note [[arxiv-2611.27350]], screened 2026-11-24, score 8/10.

## What the paper shows
A controlled-evidence benchmark for GraphRAG: four interventions (severed support path, distractors, hubs, counterfactual answer) over Wikidata probe whether the system actually integrates evidence. Quote (Abstract): "it improves controlled-state accuracy from 57.17% to 62.78% (+5.61 points; question-clustered 95% CI [+5.04, +6.17]) and broken-state accuracy from 55.41% to 67.85%."

## Why not expressible in RAG-NIMBF today
Graph/knowledge-graph retrieval is listed under "Not expressible" (reference/nimbf-capabilities.md). Beyond that, the evaluation protocol itself is new: RAG-NIMBF datasets are static (question, ground truth); there is no way to inject controlled evidence-state perturbations (remove a support edge, add a distractor or counterfactual document) into a corpus per condition.

## What RAG-NIMBF would need
- A KG retrieval adapter (retrieval over a graph store) as a new value of `rag_system_adapter` or a new retrieval strategy.
- A corpus-perturbation layer: config key `evidence_intervention: none | severed_path | distractors | hub | counterfactual` applied at dataset-build time, with per-condition reporting of the existing retrieval metrics.

## Estimated effort
Large (~2–3 weeks): KG adapter is a new component end-to-end; the intervention layer alone (corpus mutation + condition matrix) is medium (~1 week).
