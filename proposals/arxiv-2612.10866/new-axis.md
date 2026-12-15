# New axis proposal — ReLI: Reconstructive Late Interaction for Visual Document Retrieval (arxiv-2612.10866)

- Paper: https://arxiv.org/abs/2612.10866
- Verdict: **not expressible** in RAG-NIMBF today.

## What RAG-NIMBF would need
Multi-vector visual document retrieval: sparse SAE page-token codes with
page-level candidate retrieval and MaxSim reconstruction against frozen VDR
backbones. Reranking axis supports only cross-encoders; visual retrieval also
needs the parsing stage to expose page images. Needs: `late_interaction`
reranker provider + SAE-compressed index + page-image dataset path. Effort: L.
