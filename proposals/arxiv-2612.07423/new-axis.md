# New axis proposal — EdgeVDB: 324 KB On-Device Vector Database (arxiv-2612.07423)

- Paper: https://arxiv.org/abs/2612.07423
- Verdict: **not expressible** in RAG-NIMBF today.

## What RAG-NIMBF would need
A third `vector_db_backend` value via a VectorStore adapter (`edgevdb`) for
sub-millisecond on-device retrieval; current backends are `chroma` and
`lancedb` only. Also an efficiency axis (memory footprint / index size) to make
the 324 KB claim measurable. Effort: M (adapter + efficiency reporting).
