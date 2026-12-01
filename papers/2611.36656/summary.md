# 2611.36656 — Context Provisioning for LLM Agents in Experimental Spintronics (lit-RAG / wiki-RAG)

**Link:** https://arxiv.org/abs/2611.36656 · 2026-11-26 · License CC BY 4.0 · PDF in `papers/2611.36656/paper.pdf`

## Core idea
Gives LLM agents three context sources (literature, lab documentation, instruments) via MCP, backed by two on-premise RAG systems. Reports a concrete retrieval design finding: embedding figure captions beats VLM image embeddings by a wide margin, and lexical+dense fusion can hurt recall on domain corpora with recurring terms.

## Key results (verbatim)
> "On a 10,000-document physics corpus, embedding figure captions retrieves the correct figure among the top ten results for 92% of test questions (recall@10 = 0.92), compared with 0.04-0.05 for vision-language image embeddings." (Abstract)
> "Because domain terms recur across many documents in this corpus, fusing lexical with dense search lowers recall, whereas on the laboratory documentation dense retrieval reaches a page recall@10 of 0.98 and fusion does not lower it." (Abstract)

## Rubric (7/10)
- A 2 — MCP-exposed domain RAG for agents (RAG-System/mcp adapter relevant) + hybrid-fusion caveat (Retrieval axis).
- B 2 — 10k-doc corpus, recall@k ablations across two corpora.
- C 1 — open systems described, no explicit code/weights release.
- D 2 — on-premise, standard embedding models.
- E 1 — MCP context provisioning partially expressible (`rag_system_adapter: mcp`), but per-domain retrieval architectures are not config values.

## Affected axis
RAG-System / Retrieval (hybrid fusion caveat; MCP agent context provisioning).

## Source data (retrieved 2026-12-01)
Abstract + arxiv.org/html/2611.36656.
