# Retrieve, Read, or Reason? Dynamic Action Trajectory Optimization for Multimodal Document Understanding (ATOM)

arXiv: https://arxiv.org/abs/2612.21852 · Score: 8/10 · 2026-12-14

## Core idea
ATOM is a training-free inference-time agent for multimodal document understanding: it chooses among three memory-centric atomic actions (Retrieve, Read, Reason) with a Visual-Semantic Lookahead Planner that simulates future steps in a latent belief space and prunes low-value trajectories, attacking the "Paradox of Path Length" in iterative multimodal RAG.

## Key results (verbatim quotes)
> "average gains across the tested backbones (+3.81% on GLM and +3.62% on Qwen) indicate broad effectiveness across these backbones" (Abstract)

> "By simulating future steps in a latent belief space, VSLP evaluates intermediate actions via a hybrid value function, allowing the agent to prioritize promising trajectories and reduce further investment in low-value continuations" (Sec. Abstract/Intro)

> "The full-answer rollout variant provides complementary evidence. It consumes slightly more tokens than the full method (317.5k vs. 308.0k) but reaches 60.31% accuracy, 2.75 points lower." (Sec. 5.3)

## Rubric
A 2 · B 2 · C 2 · D 1 · E 1 — A=2: agentic retrieval-action planning is a new RAG technique beyond current axes; B=2: four benchmarks, two backbones, ablations; C=2: code released (github.com/SuDIS-ZJU/ATOM), CC BY 4.0; D=1: needs VLM backbones and multi-step VLM calls; E=1: agentic retrieve/read/reason loops not expressible in RAG-NIMBF config (MCP agentic mode is the closest but different).

## Relevance for RAG-NIMBF
New technique: agentic action planning over retrieval (retrieve/read/reason) with lookahead — beyond `retrieval_multihop` and MCP agentic tool use. Gap backlog candidate: `agentic-trajectory-planning`.

## Status log
- 2026-12-16 screened
