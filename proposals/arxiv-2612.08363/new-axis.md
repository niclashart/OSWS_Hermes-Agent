# New axis proposal — Threshold-able Hybrid Search with Abstention (arxiv-2612.08363)

- Paper: https://arxiv.org/abs/2612.08363
- Verdict: **not expressible** in RAG-NIMBF today (internal adapter).

## What RAG-NIMBF would need
Managed adapters already honour `retrieval_similarity_threshold`, but the
internal adapter has neither hybrid metadata+text scoring nor an abstain
decision ("retrieve the most similar available item or abstains from
retrieval", Abstract). Needs: hybrid scoring in the internal retriever + an
abstain threshold that suppresses retrieval and flags the query. Effort: M.
