# New-axis proposal — arXiv:2611.36774

**Paper:** "CLASH: Detecting Contradictions in Multi-Document Policy Corpora with a Two-Stage LLM framework" — vault note [[2611.36774]], screened 2026-12-01, score 7/10.

## What the paper shows
Two-stage LLM contradiction detection over document pairs: context-enriched retrieval of candidate pairs + contradiction-aware reranking, then pair verification within source-document context. Quote (Abstract): "CLASH achieves F1 scores between .840 and .921, while natural language inference (NLI) and whole-document prompting reach at most .340 in matched comparisons."

## Why not expressible in RAG-NIMBF today
RAG-NIMBF retrieves to answer questions; there is no corpus-consistency task (pair mining over the whole corpus), no contradiction metric, and no document-context verification stage.

## What RAG-NIMBF would need
- New benchmark stage `consistency` alongside `parsing`/`index`/`query`: pair candidate mining, contradiction reranking, document-context verification; metric `contradiction_f1`.
- Could reuse the reranker slot for the contradiction-aware scorer.

## Estimated effort
Medium (~1 week): new stage orchestrator reusing existing embedder/reranker/LLM providers.
