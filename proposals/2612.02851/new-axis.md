# New-axis proposal — arXiv:2612.02851

**Paper:** "LLM-Compiled Wiki versus RAG for Classroom Question Answering" — vault note [[2612.02851]], screened 2026-12-03, score 7/10.

## What the paper shows
Controlled comparison of query-time vector RAG vs an ingest-time LLM-compiled wiki (linked concept pages navigated at question time), with conditions separating representation from context volume. Quote (Abstract/Results per summary): the compiled wiki reaches comparable or better answer quality at lower query-time token cost on the course corpus.

## Why not expressible in RAG-NIMBF today
Corpus representation at ingest time is fixed (chunks of raw docs); there is no ingest-time LLM compilation stage and no navigation-based (linked-page) retrieval policy.

## What RAG-NIMBF would need
- New `corpus_representation: <raw_chunks | llm_compiled_wiki>` axis with an ingest-time compilation stage; a linked-page traversal retriever; token-budget conditions reuse efficiency settings.

## Estimated effort
Large (~2–3 weeks): new ingest stage + retriever; evaluation harness changes are small.
