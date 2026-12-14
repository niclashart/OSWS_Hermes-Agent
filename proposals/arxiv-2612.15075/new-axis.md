# New axis proposal — Graph-Based Evidence Retrieval for Insurance QA (arxiv-2612.15075)

- Paper: https://arxiv.org/abs/2612.15075
- Verdict: **not expressible** in RAG-NIMBF today.

## What RAG-NIMBF would need
Graph expansion over evidence links between passages after first-stage retrieval:
"Graph expansion improved Complete Evidence Recall by 28.5 and 28 percentage
points in Persian and English" (Abstract). Needs: a document-level evidence-link
index (ingestion-time) + `retrieval_graph_expansion` axis and a
complete-evidence-recall metric; also confidence-gated routing between pipelines.
Effort: L.
