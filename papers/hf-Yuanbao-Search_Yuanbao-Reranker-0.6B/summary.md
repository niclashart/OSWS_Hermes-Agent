# Yuanbao-Reranker-0.6B — Document-Grounded Synthesis and Preference Distillation for Text Reranking

Source: HF model card https://huggingface.co/Yuanbao-Search/Yuanbao-Reranker-0.6B (apache-2.0, 595.78M params, BF16, Qwen3 backbone, safetensors). GitHub: https://github.com/Yuanbao-Search/Yuanbao-Reranker. Screening date: 2026-12-15. No PDF (model release).

## Core idea
Reranker family (0.6B/4B/8B) fine-tuned from Qwen3 with document-grounded synthesis and stratified group curation (2.75M 1:3 ranking groups, teacher-screened Δ>1 hard negatives) plus bounded minimum-gap preference distillation and layerwise Adaptive LERP merging. Outputs relevance probability in [0,1] over yes/no tokens; 8,192-token context; zh/en/multilingual/code.

## Reported numbers (verbatim quotes from model card)
> "Across five comprehensive benchmark panels (CMTEB-R, MMTEB-R, BEIR, MLDR, and MTEB-Code), **Yuanbao-Reranker-0.6B** reaches **70.96 Avg.**, outperforming Qwen3-Reranker-0.6B (+3.64), jina-reranker-v3.5 (+2.78), and 1B–4B active-parameter baselines such as KaLM-Reranker-Large-R2 (69.73)." (Introduction)

Five-panel table (Introduction section "Performance across model sizes"): Qwen3-Reranker-0.6B 67.03 → Yuanbao-0.6B 71.07 (+4.03); Qwen3-Reranker-4B 71.82 → Yuanbao-4B 74.37 (+2.55); Qwen3-Reranker-8B 72.30 → Yuanbao-8B 74.68 (+2.37). BEIR panel: 61.68 (0.6B).

## License
Apache-2.0 (model card metadata and badge).

## Ready-to-use RAG-NIMBF slot
```
reranker_models:
  - null                                        # baseline (no reranker)
  - huggingface:Yuanbao-Search/Yuanbao-Reranker-0.6B   # variant
```
CrossEncoder-loadable (sentence-transformers ≥ 5.6.0; example in card uses `CrossEncoder(...).predict` / `.rank`), so E = 2 per rubric.

## Rubric
A 2 · B 2 · C 2 · D 2 · E 2 = 10 (relevant).
