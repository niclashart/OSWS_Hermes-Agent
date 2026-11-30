# New-axis proposal — arXiv:2611.31771

**Paper:** "SPARQL-Planned Single-Hop Traversal over a Live Knowledge Graph for Multi-Hop Question Answering" (arXiv:2611.31771) — vault note [[arxiv-2611.31771]], screened 2026-11-25, score 8/10.

## What the paper shows
Dense retrieval seeds candidates; an LLM plans a Wikidata traversal as SPARQL that is parsed (not executed) into a traversal plan; passages are confirmed against the KG reasoning path — precision after recall. Quote (Abstract): "we reach 62.5 / 75.1 EM/F1 on HotpotQA, 73.5 / 81.0 on 2WikiMultiHopQA, and 37.1 / 50.0 on MuSiQue, ahead of reproduced HippoRAG2, T²RAG, and IRCoT on all three benchmarks."

## Why not expressible in RAG-NIMBF today
KG traversal is not expressible ("graph RAG" gap). Specifically this needs: an external live KG endpoint (Wikidata) as a retrieval source, an LLM plan step, and a plan-parsing verification stage — none of which map to `retrieval_strategy` or `retrieval_multihop`. Also CC BY-NC-SA paper, no code released.

## What RAG-NIMBF would need
- A KG-source config block: `retrieval_kg_endpoint`, `retrieval_kg_mode: none | plan_parse` plus the planner LLM already available via `llm_models`.
- A retrieval-strategy value (e.g. `kg_confirmed_dense`) that runs dense retrieval first, then the KG plan as a filter — reproducible offline (parse-only, no live execution needed for benchmarking reproducibility, at the cost of KG-version drift in the gold labels).

## Estimated effort
Large (~2 weeks): new retrieval component with an external-service dependency; reproducibility against a live KG needs a snapshot/fixture strategy.
