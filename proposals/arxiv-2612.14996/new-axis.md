# New axis proposal — CompassRAG: Multi-Turn GraphRAG with Dynamic Evidence Memory (arxiv-2612.14996)

- Paper: https://arxiv.org/abs/2612.14996
- Verdict: **not expressible** in RAG-NIMBF today.

## What RAG-NIMBF would need
Multi-turn conversational RAG with a Dynamic Evidence Graph as traceable working
memory and query-aware relation-graph retrieval. RAG-NIMBF has no multi-turn
conversation axis and no graph retrieval. Needs: `conversation_turns` axis, an
evidence-memory component, and a graph adapter. Effort: L.
