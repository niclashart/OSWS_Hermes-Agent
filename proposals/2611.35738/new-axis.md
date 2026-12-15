# New-axis proposal — arXiv:2611.35738

**Paper:** "Federated Agentic RAG for Service Policy Consultation (FARAG)" — vault note [[2611.35738]], screened 2026-11-30, score 7/10.

## What the paper shows
Per-domain agents retrieve only from their own corpora and return typed evidence records; a user-side persona agent routes queries and masks sensitive attribute release. Quote (Abstract): "comprehensive experiments show that FARAG matches the answer quality of centralized agentic RAG while using about 35% fewer tokens per turn."

## Why not expressible in RAG-NIMBF today
The `mcp` adapter covers agentic tool use over one system, but there is no notion of multiple scoped corpora with per-domain routing, typed evidence records, or privacy masking of released attributes.

## What RAG-NIMBF would need
- Config key `retrieval_federation: <none | per-domain>` with a corpus-scope list; a routing agent in front of the existing MCP agentic mode; a `privacy_release_mask` setting for context fields passed to the generator.

## Estimated effort
Large (~2+ weeks): multi-adapter orchestration plus a routing LLM stage; privacy masking is prompt/schema work.
