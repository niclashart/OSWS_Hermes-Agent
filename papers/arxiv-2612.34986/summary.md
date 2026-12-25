# Rashomon Recall: What Makes a Memory System Win, Architecture or Benchmark?

https://arxiv.org/abs/2612.34986

## Core idea
The paper takes apart one conversational memory (ICE) and one test (LSREP, which re-asks questions as history grows against changing keys) to separate architecture effects from benchmark effects. It splits failures into not found, not kept and misread.

## Key results
> "With a 2,000-token memory, plain vector search with dates is 11.1 points ahead of ICE, a memory we built, on LongMemEval, and ICE is 17.4 points ahead on six people's real chat histories" (Sec. Abstract)

> "on long real chats at a 2,000-token budget one part carries ICE's lead, a reranker" (Sec. Abstract)

## Rubric: 8/10
- A 2: new replay evaluation protocol
- B 2: three public benchmarks plus 19 histories, five memories
- C 2: released harness, Apache-2.0 repository
- D 2: local models (Qwen3 0.6B embedder/reranker, Gemma 4 E4B)
- E 0: conversational replay needs a new harness

## Affected axis
Evaluation. Not expressible: no multi-turn/memory evaluation (gaps `conversational-memory`, `evaluation-run-protocols`).
