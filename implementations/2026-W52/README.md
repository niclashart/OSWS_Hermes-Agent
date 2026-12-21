# Implementation check 2026-W52

| id | title | RAG-NIMBF | Blueprint | proposed | reason |
|---|---|---|---|---|---|
| hf-Yuanbao-Search_Yuanbao-Reranker-0.6B | Yuanbao-Reranker-0.6B | exists (main@628bf0f) | missing (feat/mcp-integration@4c1ad22) | yes | Blueprint has no reranking stage; NIMBF takes the model as config value |
| hf-Yuanbao-Search_Yuanbao-Reranker-4B | Yuanbao-Reranker-4B | exists | missing | covered | same reranking stage; 4B near 24 GB edge, only a model-id swap |
| arxiv-2612.26959 | Alambic: Open Medical Rerankers | exists | missing | covered | same reranking stage; models are drop-in ids (CPU-capable) |
| arxiv-2612.27849 | AgreRank (consensus-anchored expansion) | partial | partial | yes (Blueprint) | hybrid exists in both; expansion missing; NIMBF variant deferred |
| arxiv-2612.23682 | Faithful but Wrong (romanized code-mixed) | partial | not-applicable | no | evidence is a testbed + metric finding, no code license found (C=1); metric expressible via `custom_metrics`, multi-query fusion covered by gap note |
