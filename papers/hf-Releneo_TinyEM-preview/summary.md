# Releneo/TinyEM-preview (model card summary)

Source: https://huggingface.co/Releneo/TinyEM-preview (CC BY-NC 4.0, 8.9M params, sentence-transformers with `trust_remote_code=True`).

## Card facts
- 8.9M params, 35 MB file, 256-dim vectors, 1,024-token context, English only, experimental preview (weights will change).
- Loadable via `SentenceTransformer("Releneo/TinyEM-preview", trust_remote_code=True)` — but requires remote code (`custom_code`).

## Reported results (verbatim)
> "TinyEM scores **58.1** on MTEB (eng, v2). Among models under 10M parameters with complete public MTEB results, the best scores 52.3." (Model card)
> "**Within 0.4 points of `nomic-embed-text-v1.5`**, which is 15 times its size." (Model card)

## Ready-to-use slot
`embedding_models: huggingface:Releneo/TinyEM-preview` — technically sentence-transformers-loadable, but needs `trust_remote_code=True` and CC BY-NC license (non-commercial).

## Rubric
A 1 · B 1 · C 1 · D 2 · E 1 — A=1: does not beat models RAG-NIMBF users already run (nomic within 0.4, i.e. slightly behind); B=1: MTEB results present but self-reported card numbers; C=1: CC BY-NC + trust_remote_code; E=1: custom code, not a plain ST model.

**Decision: score 6 → logged** (below threshold 7).
