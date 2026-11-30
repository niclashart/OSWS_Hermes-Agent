# New-axis proposal — arXiv:2611.28519

**Paper:** "SupportChain: Trace-Calibrated Aggregation of Quote-Grounded Reasoning Chains for Multi-Hop RAG with Small Readers" (arXiv:2611.28519) — vault note [[arxiv-2611.28519]], screened 2026-11-24, score 8/10.

## What the paper shows
Index-free multi-hop RAG: question split into hops, each hop answer bound to a quoted sentence, each execution scored from its own trace, executions merged by answer support with early stopping. Quote (Abstract): "With a 9B reader under the HippoRAG~2 protocol, SupportChain reaches 63.0 F1 on MuSiQue, above the best earlier result of 59.2, which used a 20B reader."

## Why not expressible in RAG-NIMBF today
`retrieval_multihop` only does iterative retrieval with follow-up queries and result merging. SupportChain needs: hop decomposition with per-hop quoting, trace-based scoring of executions, cross-execution answer aggregation, and early stopping — an orchestration policy, not a retrieval parameter.

## What RAG-NIMBF would need
- A new retrieval/execution strategy value (e.g. `retrieval_strategy: trace_merged_multihop`) with its own component: hop planner, quote binder, trace scorer, aggregator.
- No new metric required (F1/EM on multi-hop datasets already supported).

## Estimated effort
Medium-large (~1.5 weeks): one new strategy component behind the existing retrieval interface, plus config keys for max executions and early-stop threshold.
