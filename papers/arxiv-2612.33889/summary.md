# Do RAG pipelines benefit from query-biased snippets?

https://arxiv.org/abs/2612.33889

## Core idea
Replaces the top-5 retrieved Wikipedia pages with extractive or abstractive query-biased snippets, or query-independent representations, and compares accuracy and query-time latency with the original pages.

## Key results
> "no snippet method consistently improved answer accuracy over the original pages. Extractive snippets cut query-time latency by over 75%, but at substantially lower accuracy." (Sec. Conclusion)

> "A pre-computed section summary, by contrast, retains most of the pages’ accuracy at about a third of their latency." (Sec. Conclusion)

## Rubric: 7/10
- A 2: new context-representation options
- B 2: KILT-NQ and KILT-TriviaQA, three generators, full-page baseline
- C 0: no code linked
- D 2: open generator models
- E 1: needs a context transformation component

## Affected axis
New-Techniques. Not expressible: no context compression or summary index (gaps `context-compression-selection`, `ingestion-llm-enrichment`).
