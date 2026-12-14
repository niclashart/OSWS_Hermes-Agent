# New axis proposal — OTKnow: Closed-Book OT Knowledge with Oracle-RAG Control (arxiv-2612.15217)

- Paper: https://arxiv.org/abs/2612.15217
- Verdict: **not expressible** in RAG-NIMBF today (dataset side).

## What RAG-NIMBF would need
The direct-vs-oracle-RAG control design maps to `retrieval_mode: direct` vs
`retrieval`, which RAG-NIMBF already has; what is missing is the dataset adapter
for the OT-device benchmark (486 questions, device-manual corpus) via
`hf-generic` or a dedicated adapter, so the 86-97% oracle-RAG lift is
reproducible. Effort: S/M (dataset adapter only).
