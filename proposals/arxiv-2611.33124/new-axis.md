# New-axis proposal — arXiv:2611.33124

**Paper:** "SAG-Mem-1.0 Technical Report" (arXiv:2611.33124) — vault note [[arxiv-2611.33124]], screened 2026-11-25, score 7/10.

## What the paper shows
Conversational long-term memory keeping full dialogue chunks with a BM25 lexical index (no LLM memory construction); evidence evaluation and lexical cues drive a second query-time retrieval round. Quote (Abstract): "On LongMemEval, it exceeds the strongest compared baseline by 7.20 points."

## Why not expressible in RAG-NIMBF today
Two dependencies on missing capabilities: (1) hybrid BM25 + dense retrieval is not expressible in the internal adapter (`retrieval_strategy: similarity|mmr` only); (2) the evidence-evaluation-driven second retrieval round is a query-expansion loop beyond HyDE and multi-hop follow-ups.

## What RAG-NIMBF would need
- `retrieval_strategy: hybrid` (BM25 + dense, shared with [[arxiv-2611.29966]]).
- A query-expansion value like `retrieval_use_evidence_expansion: true`: an LLM judges whether retrieved evidence suffices and formulates lexical follow-up cues for round 2.

## Estimated effort
Medium: BM25 fusion is the bigger piece (~1 week); the evidence-expansion round adds ~2–3 days on top. LongMemEval-style conversational datasets would need an `hf-generic`/`jsonl` adapter anyway (already available).
