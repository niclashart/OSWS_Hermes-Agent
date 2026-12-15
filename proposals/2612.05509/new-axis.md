# New-axis proposal — arXiv:2612.05509

**Paper:** "PharmkGPT: A KG Enhanced RAG Framework for Reliable Biomedical Question Answering" — vault note [[2612.05509]], screened 2026-12-04, score 8/10.

## What the paper shows
Domain KG built from 284,698 PubMed abstracts (61,356 entities, 1.42M relationships) drives retrieval; evaluated on an expert-reviewed 1,045-question benchmark and PubMedQA PQA-L. Quote (Results): "PharmkGPT achieved 95.62% accuracy, exceeding the strongest evaluated RAG baseline, HippoRAG2 (88.38%), by 7.23 percentage points"; "Exact-source Recall@10 reached 97.13%."

## Why not expressible in RAG-NIMBF today
Knowledge-graph retrieval is a listed gap; additionally the KG here is pre-built domain-curated, which does not fit any ingest stage.

## What RAG-NIMBF would need
- Generic graph-retriever component (as for SHREK/Ontology-RAG) plus a `graph_source: <built | external>` option to plug a pre-built KG; biomedical dataset adapter.

## Estimated effort
Large; preferably implemented jointly with the generic graph-retrieval axis (shared component).
