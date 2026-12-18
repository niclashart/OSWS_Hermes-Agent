# ZooWork-Instinct-Reranker-4B (model card summary)

Source: https://huggingface.co/srpone/zoowork-instinct-reranker-4b (Apache 2.0, 4.66B params, Qwen3.5-4B LoRA finetune). Paper: https://arxiv.org/abs/2612.00868 (Instinct-Reranker: From Ranking to Decisions in Retrieval). Code: https://github.com/SerendipityOneInc/instinct-reranker

## Card facts
- 4B generalist reranker and decision model: scores `P(yes)` in [0,1] rank candidates; fixed threshold 0.5 keeps/abstains across tasks without per-task tuning.
- Documents up to 2,048 tokens; one forward pass per (query, document) pair; scores cacheable.
- Inference via transformers (`AutoModelForCausalLM`, left-padded chat prompt, `P(yes|yes or no)` at last position) — **not** a plain sentence-transformers `CrossEncoder` (no CrossEncoder pipeline shown; requires Qwen3.5 support in transformers).

## Reported results (verbatim)
> "**Best average at its size**: 66.98 on nine benchmark families, vs 63.49 for `Qwen3-Reranker-4B`, the strongest open reranker of 4B or less that we evaluated (+3.49)." (Model card, Highlights)
> "above `Qwen3-Reranker-8B` (64.22), 2× its size." (Model card, Highlights)
> "Set F1 67.2 vs 55.0 and abstention 75.3 vs 65.1 for `Qwen3-Reranker-4B`." (Model card, threshold table)

## Ready-to-use slot
`reranker_models: huggingface:srpone/zoowork-instinct-reranker-4b` — would need a new provider path: RAG-NIMBF rerankers are sentence-transformers `CrossEncoder`; this model is a causal-LM scorer (E=1). The keep/abstain threshold decision is also not expressible (`reranker_top_k` is the only filter).

## Rubric
A 2 · B 2 · C 2 · D 1 · E 1 — beats Qwen3-Reranker-4B by +3.49 avg on 9 benchmarks and the 8B class (A/B); Apache 2.0 (C); 4.7B BF16 near 24 GB edge (D=1); causal-LM scorer, not CrossEncoder-loadable (E=1).

## Note
Card's benchmark set is self-reported (B could be 1), but the evaluated baselines include the standard open rerankers on public benchmarks; scored B=2 given the breadth (BEIR, MTEB-R, BRIGHT, RTEB, MIRACL, STaRK, ...).
