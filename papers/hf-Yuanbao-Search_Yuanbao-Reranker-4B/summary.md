# Yuanbao-Search/Yuanbao-Reranker-4B (model card summary)

Source: https://huggingface.co/Yuanbao-Search/Yuanbao-Reranker-4B (Apache 2.0, Qwen3-4B base). Family: 0.6B / 4B / 8B. Code: https://github.com/Yuanbao-Search/Yuanbao-Reranker

## Card facts
- 4B params, 8,192-token context, scores in [0,1]; zh/en/multilingual/long-document/code retrieval.
- Trained on 2.75M 1:3 ranking groups via answer-first / query-type-guided synthesis, three-stage curation funnel, difficulty-stratified negative mining (teacher-screened Δ > 1).
- Bounded minimum-gap preference distillation + layerwise Adaptive LERP merging (zero inference overhead).

## Reported results (verbatim)
> "Across five comprehensive benchmark panels (CMTEB-R, MMTEB-R, BEIR, MLDR, and MTEB-Code), **Yuanbao-Reranker-4B** reaches **73.63 Avg.**, improving over Qwen3-Reranker-4B (72.13) by 1.50 points, KaLM-Reranker-Large-R2 (69.73) by 3.90 points, and surpassing the Qwen3-Reranker-8B teacher (72.68) by 0.95 points." (Model card, Introduction)

## Ready-to-use slot
`reranker_models: huggingface:Yuanbao-Search/Yuanbao-Reranker-4B` — CrossEncoder-loadable (transformers/sentence-transformers, vllm tags on card).

## Rubric
A 2 · B 2 · C 2 · D 1 · E 2 — beats Qwen3-Reranker-4B and its own 8B teacher on five panels; Apache 2.0; 4B BF16 near the 24 GB edge (D=1); CrossEncoder-loadable.
