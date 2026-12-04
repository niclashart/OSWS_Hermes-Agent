# LLM-Compiled Wiki versus RAG for Classroom Question Answering

arXiv:2612.02851 · Score 7/10 · Axis: New-Techniques (ingest-time corpus representation)

## Core idea
Controlled comparison on one authentic course corpus (81 docs, ~235k tokens): query-time vector RAG vs an ingest-time LLM-compiled wiki (linked concept pages with citations, navigated at question time), with five conditions separating representation from context volume and two token budgets.

## Results (verbatim quotes)
> "Wiki navigation is more accurate on questions that link several course topics, 9.96 vs. 9.49 out of 10 with a 95% CI on the difference of 0.24 to 0.73" (Abstract)
> "RAG retrieval is slightly ahead on single-topic questions, 9.93 vs. 9.73" (Abstract)
> "Wiki navigation matched the whole-wiki condition while only reading about 14% of the wiki." (Abstract)
> "With everything in context, the two representations were indistinguishable, though the costs were widely different with RAG retrieval using almost 4 times the number of tokens." (Abstract)

## Rubric
A 2 · B 1 · C 1 · D 2 · E 1 — corpus representation at ingest vs retrieval policy at query time is a real axis gap; but one course corpus, 100 questions, single LLM judge, no code.

## Relevance for RAG-NIMBF
Not expressible today: NIMBF's `corpus_parser` produces Markdown for chunking, but there is no ingest-time corpus-compilation stage (LLM-built linked wiki) as an experimental condition. A `corpus_representation: raw|compiled-wiki` axis would be needed. Vault: [[New-Techniques]].

## Status log
- 2026-12-04 screened
