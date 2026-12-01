# 2611.35738 — FARAG: Federated Agentic RAG for Service Policy Consultation

**Link:** https://arxiv.org/abs/2611.35738 · 2026-11-26 (AJCAI 2026 preprint) · PDF in `papers/2611.35738/paper.pdf`

## Core idea
Inference-time federated agentic RAG: per-domain agents retrieve only from their own corpora and return typed evidence records (claims, sources, applicability conditions); a user-side persona agent controls query-history routing and releases only the user attributes required by the evidence (typed release masks sensitive values).

## Key results (verbatim)
> "comprehensive experiments show that FARAG matches the answer quality of centralized agentic RAG while using about 35% fewer tokens per turn." (Abstract)
> "Typed privacy transmission keeps answer quality close to that of plain FARAG, and drives audited raw sensitive-value exposure to zero across the evaluated models." (Abstract)

Setup: five Australian government policy domains, four models (closed + open, two sizes), multi-turn synthetic profiles.

## Rubric (7/10)
- A 2 — federated multi-agent retrieval topology with privacy-controlled attribute release (new RAG-System technique).
- B 1 — own consultation setting with synthetic profiles; limited external baselines.
- C 1 — no code release stated.
- D 2 — open models at two sizes included.
- E 1 — multi-agent routing/privacy topology not expressible as a NIMBF config (mcp agentic rounds only).

## Affected axis
New-Techniques / RAG-System (federated domain-scoped retrieval + typed attribute release).

## Source data (retrieved 2026-12-01)
Abstract + arxiv.org/html/2611.35738.
