# ProofKV: Compiling Complete Evidence Chains into Reusable KV Memory for Structured-Evidence QA

**arXiv:** https://arxiv.org/abs/2612.14415 · **Date:** 2026-12-10 · **Score:** 8/10
**Axis:** New-Techniques · Code: https://github.com/XingjianZhang-dev/ProofKV (License: CC BY 4.0)

## Core idea
Composes complete evidence chains from a reusable document-level evidence index and prefills the decoder only over chain positions under a KV-byte budget; chain-completeness beats independent span ranking.

## Key results (verbatim quotes)
> "On five structured-evidence QA tasks with two decoders and exact 128/256/512-token caps, ProofKV is the best compact method in every cell: +13.32 F1 over same-scorer independent ranking and +19.33 over LLMLingua-2 at identical token counts" (Abstract)

## Rubric score: 8/10
- A=2: clear new RAG technique / axis option
- B=2: multiple datasets, strong baselines
- C=2: open code/weights
- D=1: needs larger hardware
- E=1: new component or provider needed

## Affected RAG-NIMBF axis
New-Techniques
