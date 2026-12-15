# Retrieval-Optimal is not Knowledge-Optimal: Disentangled Agentic Search with Confidence Shaping (DISC)

**arXiv:** https://arxiv.org/abs/2612.20834 · 2026-12-14 · Zhou et al., BIT/NTU/SMU · Code: https://github.com/zuochao912/Disc

## Core idea
Agentic RAG agents trained with a single policy entangle subquery generation with evidence reasoning, so retrieval-effective "detour" subqueries can weaken grounding in retrieved evidence. DISC splits agentic retrieval into a retrieval policy (adapts to retriever interaction) and a knowledge policy (decides if accumulated evidence suffices), jointly trained with RL where the knowledge policy's confidence gain shapes the retrieval reward. The learned critic doubles as a knowledge-state estimator for refusal decisions.

## Results
> "Across four multi-hop question-answering benchmarks, Disc outperforms recent agentic retrieval systems. Moreover, the critic learned by the knowledge policy serves as a knowledge-state estimator, enabling more reliable refusal decisions." (Abstract)

## Rubric
A 2 · B 2 · C 1 · D 1 · E 0 — new agentic-RAG technique (self-reflective class), strong multi-benchmark evidence, but requires an RL training loop (GRPO-style) on multi-hop QA; license not stated in repo metadata checked.

## Relevance for RAG-NIMBF
Not expressible: NIMBF's only agentic option is MCP `agentic` execution mode; trained dual-policy search agents would need a new adapter class plus training infrastructure. Candidate for `new-axis.md` if the technique matures.

## Status log
- 2026-12-15 screened (score 6, logged)
