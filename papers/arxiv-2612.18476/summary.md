# Lost in the Expansion: Anchor-Guided Tuning for Expansion-Robust LLM Reranking (arxiv-2612.18476)

arXiv: https://arxiv.org/abs/2612.18476 · Code: https://github.com/BdLI-group/AGLET

## Core idea
Deeper candidate pools for generative listwise rerankers can *lose* evidence already found at shallow depth ("lost in the expansion"). The authors propose a gain-harm decomposition and AGLET, a plug-and-play RL-style tuning objective: the frozen backbone's shallow-pool ranking serves as an anchor; rollouts on expanded pools are rewarded for gains and penalized for evidence displacement. Inference interface unchanged.

## Results
> "Across diverse generative listwise rerankers spanning 4B and 7B models, AGLET delivers consistent ranking improvements across all evaluated models, with its advantage persisting stably even on deeper candidate pools." (Abstract)
> "AGLET improves evidence retention while reducing harm, thereby enhancing both ranking quality and robustness against evidence displacement." (Abstract)
> "Across seven backbones, multiple benchmarks, and candidate depths, AGLET consistently improves expansion robustness" (Conclusion)

## Rubric score: 8/10
- A 2 — new RAG technique (expansion-robust reranker training) touching the Reranking axis; also reveals a candidate-depth trade-off worth benchmarking.
- B 2 — multiple models (4B/7B, seven backbones), multiple benchmarks and depths, ablations.
- C 1 — code released, license not stated in the paper/README checked only superficially.
- D 1 — tuning requires RL-style training runs of 4B–7B models; inference is feasible on consumer GPUs, training is borderline.
- E 1 — RAG-NIMBF supports only cross-encoder rerankers (`reranker_models` via sentence-transformers `CrossEncoder`); LLM-listwise rerankers = new provider, and a training objective is not a config value.

## Affected axis
Reranking (new provider: generative listwise reranker; plus training objective → New-Techniques)

## Relevance for RAG-NIMBF
The *technique* (listwise LLM reranker with candidate-expansion depth) is not expressible today: RAG-NIMBF only supports cross-encoder `reranker_models` and has no reranker candidate-depth axis. Weekly fit check: new-axis.md.
