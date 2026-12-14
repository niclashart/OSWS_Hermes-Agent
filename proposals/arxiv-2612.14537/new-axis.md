# New axis proposal — Beyond Hallucinated References: Claim-Verification Benchmark (arxiv-2612.14537)

- Paper: https://arxiv.org/abs/2612.14537
- Verdict: **not expressible** in RAG-NIMBF today.

## What RAG-NIMBF would need
Citation-grounded claim verification as a task: dataset adapter for the three
verification datasets (real but misused sources) plus a citation-faithfulness
metric (does the cited source actually support the claim) beyond RAGAS
faithfulness. "Increasing retrieval depth does not reliably improve Macro-F1"
(Abstract) makes retrieval-depth vs verification-quality a measurable grid.
Effort: M.
