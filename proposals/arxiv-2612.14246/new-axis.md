# New axis proposal — BadCarrier: GraphRAG Prompt Injection (arxiv-2612.14246)

- Paper: https://arxiv.org/abs/2612.14246
- Verdict: **not expressible** in RAG-NIMBF today (no GraphRAG adapter, no security metrics).

## What RAG-NIMBF would need
GraphRAG retrieval adapter (query-to-graph mapping, propagation, graph-to-text
projection) plus a prompt-injection success metric (marker elicitation rate) to
benchmark the graph-object vs exposed-text gap; "BadCarrier elicits a harmless
marker from GPT-4o-mini in 52.1-92.9% of answers" (Abstract). Needs: graph
adapter analogous to the MCP agentic mode + `attack_type` config for security
evaluation. Effort: L.
