# RAG-NIMBF capabilities

Generated from RAG-NIMBF issue-136-radar-eval-protocol@18de018b on 2026-12-20 by `scripts/capability_summary.py`.
Do not edit by hand: regenerate after pulling RAG-NIMBF.

## How an experiment manifest works

`experiments/*.yaml` has `settings:` (applied to every run) and `matrix:` (lists, expanded
as a cartesian product). Both accept any `BenchmarkConfig` field listed under
[Config knobs](#config-knobs). Plural matrix aliases: `chunking_strategies` → `chunking_strategy`, `chunk_sizes` → `chunk_size`, `chunk_overlaps` → `chunk_overlap`, `llm_models` → `llm_model`, `embedding_models` → `embedding_model`, `prompt_templates` → `prompt_template`, `reranker_models` → `reranker_model`, `dataset_names` → `dataset_name`, `parser_adapters` → `parser_adapter`, `dataset_subsets` → `dataset_subset`, `dataset_sample_sizes` → `dataset_sample_size`.
Model IDs take a provider prefix (generators `ollama:`, `openai:`; embeddings and rerankers `huggingface:`); unprefixed means Ollama.
Run with `python -m benchmark.worker run experiments/<name>.yaml --run-dir results/<runN>`.

Anything not listed here is not expressible today. In the RAG Research Radar such
capabilities are tracked as gap notes (`vault/Gaps/`), not in this file.

## Axes

| Axis | Supported values | Knobs |
|---|---|---|
| Chunking | `character`, `markdown`, `recursive`, `text`, `token`, `transformers`, `paragraph`, `semantic` | `chunk_size`, `chunk_overlap`, `chunking_strategy`, `semantic_breakpoint_type`, `semantic_breakpoint_amount` |
| Embedding | `ollama:<model>` (or bare Ollama name), `huggingface:<hf-id>` | `embedding_model`, `embedding_ollama_base_url`, `embedding_ollama_api_key` |
| Retrieval | `similarity`, `mmr`, `hybrid`; `hybrid` = BM25 + dense with reciprocal rank fusion (k=60), weighted by `retrieval_hybrid_alpha`; multi-hop rounds; managed-system candidate/threshold/keyword knobs; `retrieval_mode: direct` = no-retrieval baseline | `retrieval_top_k`, `retrieval_strategy`, `retrieval_fetch_k`, `retrieval_mmr_lambda`, `retrieval_hybrid_alpha`, `retrieval_use_hyde`, `retrieval_multihop`, `retrieval_multihop_rounds`, `retrieval_mode`, `custom_retrieval_metrics_mode`, `retrieval_candidate_k`, `retrieval_similarity_threshold`, `retrieval_vector_similarity_weight`, `retrieval_keyword_enabled` |
| Query-Transformation | HyDE on/off; multi-hop follow-up queries (see Retrieval) | `retrieval_use_hyde` |
| Reranking | none or cross-encoder `<provider>:<model>` with provider `huggingface` | `reranker_model`, `reranker_top_k` |
| Prompting | `abstain_strict`, `answer_partial`, `chain_of_note`, `cited`, `concise`, `cot`, `detailed`, `finqa`, `minimal`, `no_context`, `question_first` | `prompt_template`, `llm_answer_strip_mode`, `llm_answer_value_fallback` |
| Generator | `ollama:<model>`, `openai:<model>` (OpenAI-compatible endpoint) | `llm_model`, `max_new_tokens`, `generation_context_k`, `generation_temperature`, `generation_top_p`, `generation_presence_penalty`, `generation_frequency_penalty` |
| Vector-Store | `chroma`, `lancedb` | `vector_db_backend`, `lancedb_path` |
| RAG-System | `http`, `internal`, `mcp`, `optimaiserag`, `ragflow`; more via plugin modules (`RAG_ADAPTER_MODULES` env) | `rag_system_adapter`, `rag_adapter_accepts`, `rag_http_endpoint_url`, `rag_http_timeout_seconds`, `rag_http_answer_field`, `rag_http_contexts_field`, `rag_http_metadata_field`, `rag_http_timings_field`, `rag_http_headers`, `rag_http_auth_header`, `rag_http_auth_value`, `mcp_transport`, `mcp_server_url`, `mcp_command`, `mcp_args_json`, `mcp_env_vars`, `mcp_http_headers_json`, `mcp_tool_name`, `mcp_question_argument`, `mcp_top_k_argument`, `mcp_tool_arguments_json`, `mcp_result_mode`, `mcp_result_field`, `mcp_timeout_seconds`, `mcp_execution_mode`, `mcp_allowed_tools_json`, `mcp_max_agent_rounds`, `mcp_agent_tool_result_char_budget`, `mcp_max_retries`, `mcp_retry_backoff_seconds`, `mcp_continue_on_error`, `mcp_corpus_path`, `mcp_enforce_fairness`, `enterprise_rag_blueprint_path`, `enterprise_rag_mcp_transport`, `enterprise_rag_mcp_endpoint_url`, `enterprise_rag_mcp_enabled`, `enterprise_rag_mcp_retrieval`, `enterprise_rag_mcp_decline_judge`, `enterprise_rag_mcp_roles`, `enterprise_rag_mcp_subject`, `enterprise_rag_mcp_prompt_key`, `enterprise_rag_mcp_used_model`, `enterprise_rag_mcp_timeout_seconds`, `enterprise_rag_mcp_index_corpus`, `enterprise_rag_mcp_apply_settings`, `enterprise_rag_mcp_query_refinement`, `enterprise_rag_mcp_guardrails`, `enterprise_rag_mcp_llm_api_key_env`, `rag_managed_base_url`, `rag_managed_api_key_env`, `rag_managed_request_timeout_seconds`, `rag_managed_poll_interval_seconds`, `rag_managed_poll_timeout_seconds`, `rag_managed_reuse_resources`, `rag_managed_cleanup`, `rag_managed_dataset_prefix`, `rag_managed_options_json`, `ingestion_method`, `ingestion_options_json` |
| Datasets | `csv`, `dp-bench`, `hf-generic`, `jsonl`, `jsonl-shared`, `multihop-generic`, `olmocr-bench`, `omnidocbench`, `ragas-wikiqa`, `ragbench`, `ragperf-wikipedia-nq`, `squad`, `t2-ragbench` | `dataset_name`, `dataset_subset`, `dataset_sample_size`, `dataset_path`, `dataset_corpus_path`, `dataset_split`, `dataset_question_field`, `dataset_ground_truth_field`, `dataset_context_field`, `dataset_metadata_field`, `dataset_license`, `dataset_research_only` |
| Document-Parsing | parser adapters `http` or a plugin; `benchmark_stage: parsing` | `parser_adapter`, `parser_version`, `parser_adapter_modules`, `parser_http_endpoint_url`, `parser_http_model`, `parser_http_prompt`, `parser_http_timeout_seconds`, `parser_http_headers`, `parser_plugin_module`, `parser_plugin_attribute`, `corpus_parser` |
| Evaluation | RAGAS, custom and gold-label metrics (see [Metrics](#metrics)), MLflow scorers | `eval_critic_ollama_base_url`, `eval_critic_ollama_api_key`, `eval_critic_openai_compat_base_url`, `eval_critic_openai_compat_api_key`, `eval_critic_max_tokens`, `eval_critic_llm`, `eval_critic_embedding`, `custom_metrics_bert_model`, `eval_critic_thinking_control`, `eval_critic_temperature`, `eval_critic_max_workers`, `eval_critic_max_retries`, `ragas_enabled`, `ragas_metrics`, `custom_metrics_enabled`, `mlflow_scorers`, `mlflow_code_scorers` |
| Efficiency | LLM load test, latency, token cost | `llm_performance_enabled`, `llm_performance_call_counts`, `llm_performance_warmup`, `llm_performance_timeout_seconds`, `llm_performance_source` |

## Not expressible today

Open gap notes of the RAG Research Radar (read from `vault/Gaps/` when this file was
generated). Papers that need one of these get evidence in the gap note, not a proposal.

| Gap | Axis | Papers | Note |
|---|---|---|---|
| Context compression / selection under a token budget | New-Techniques | 14 | `vault/Gaps/context-compression-selection.md` |
| Conversational / agent memory lifecycle and multi-turn retrieval | New-Techniques | 7 | `vault/Gaps/conversational-memory.md` |
| Evaluation run protocols: multi-run, judge reliability, dialogue simulation, diagnostics | Evaluation | 6 | `vault/Gaps/evaluation-run-protocols.md` |
| Evidence-sufficiency gates, stopping criteria and calibrated evidence sets | New-Techniques | 4 | `vault/Gaps/evidence-sufficiency-gate.md` |
| Graph / knowledge-graph retrieval | Retrieval | 13 | `vault/Gaps/graph-retrieval.md` |
| Grounding, hallucination, attribution and abstention metrics | Evaluation | 9 | `vault/Gaps/grounding-abstention-metrics.md` |
| Hybrid retrieval beyond BM25 + dense RRF: metadata scoring, hierarchy, evidence expansion | Retrieval | 6 | `vault/Gaps/hybrid-fusion.md` |
| Index-update / revision-churn evaluation | Chunking | 2 | `vault/Gaps/index-update-evaluation.md` |
| Learned / LLM-assisted ingestion: contextual prefixes, supervised chunking, compiled corpora | Chunking | 3 | `vault/Gaps/ingestion-llm-enrichment.md` |
| Late-interaction / multi-vector retrieval and reranking (ColBERT, MaxSim) | Retrieval | 4 | `vault/Gaps/late-interaction-retrieval.md` |
| LLM / generative reranker providers and reranker cascades | Reranking | 10 | `vault/Gaps/llm-reranker-cascade.md` |
| Unclustered single-paper gaps (corpus consistency task, stratified / domain dataset adapters) | New-Techniques | 3 | `vault/Gaps/misc-unclustered.md` |
| Multimodal (image / visual-document) retrieval, reranking and evaluation | New-Techniques | 4 | `vault/Gaps/multimodal-retrieval.md` |
| Query decomposition, planning and expansion beyond HyDE / multi-hop follow-ups | Query-Transformation | 6 | `vault/Gaps/query-decomposition.md` |
| Per-query routing among retrievers, workflows and corpora | New-Techniques | 4 | `vault/Gaps/query-routing.md` |
| Robustness axis: corpus poisoning / injection attacks and guardrail defenses | New-Techniques | 8 | `vault/Gaps/robustness-poisoning.md` |
| Fine-tuned / adapter-based generators and trained retrievers | Generator | 3 | `vault/Gaps/trained-model-adapters.md` |
| Pluggable ANN index / quantization and additional vector-store backends | Vector-Store | 2 | `vault/Gaps/vector-index-backends.md` |

## Metrics

- RAGAS (LLM critic, `ragas_metrics` selects a subset): `faithfulness`, `answer_relevancy`, `answer_correctness`, `context_precision`, `context_recall`, `semantic_similarity`
- Custom per-sample metrics (`custom_metrics_enabled`): `hit@1`, `ndcg@1`, `recall@1`, `hit@3`, `ndcg@3`, `recall@3`, `hit@5`, `ndcg@5`, `recall@5`, `context_relevance`, `vec_dist_q_gt`, `vec_dist_q_answer`, `answer_in_context`, `rouge_l`, `bleu`, `meteor`, `bert_score_precision`, `bert_score_recall`, `bert_score_f1`
- Gold-label retrieval metrics (datasets with gold doc IDs): `hit@1`, `ndcg@1`, `recall@1`, `supporting_fact_coverage@1`, `hit@3`, `ndcg@3`, `recall@3`, `supporting_fact_coverage@3`, `hit@5`, `ndcg@5`, `recall@5`, `supporting_fact_coverage@5`
- Regression benchmark retrieval prefixes (`benchmark.regression`): `hit@`, `recall@`, `ndcg@`, `mrr`, `relevant_sentence_recall`, `supporting_fact_coverage@`

## Config knobs

| Field | Type | Default |
|---|---|---|
| `llm_model` | str | `required` |
| `llm_provider` | str | `required` |
| `embedding_model` | str | `required` |
| `chunk_size` | int | None | `required` |
| `chunk_overlap` | int | None | `required` |
| `chunking_strategy` | str | `required` |
| `retrieval_top_k` | int | `required` |
| `max_new_tokens` | int | `required` |
| `ollama_base_url` | str | `required` |
| `ollama_api_key` | str | None | `required` |
| `openai_compat_base_url` | str | None | `required` |
| `openai_compat_api_key` | str | None | `required` |
| `llm_ollama_base_url` | str | None | `required` |
| `llm_ollama_api_key` | str | None | `required` |
| `llm_openai_compat_base_url` | str | None | `required` |
| `llm_openai_compat_api_key` | str | None | `required` |
| `eval_critic_ollama_base_url` | str | None | `required` |
| `eval_critic_ollama_api_key` | str | None | `required` |
| `eval_critic_openai_compat_base_url` | str | None | `required` |
| `eval_critic_openai_compat_api_key` | str | None | `required` |
| `embedding_ollama_base_url` | str | None | `required` |
| `embedding_ollama_api_key` | str | None | `required` |
| `eval_critic_max_tokens` | int | `required` |
| `dataset_name` | str | `required` |
| `dataset_subset` | str | `required` |
| `dataset_sample_size` | int | `required` |
| `eval_critic_llm` | str | `required` |
| `eval_critic_embedding` | str | `required` |
| `custom_metrics_bert_model` | str | None | `None` |
| `dataset_path` | str | None | `None` |
| `eval_critic_thinking_control` | str | `'chat_template_kwargs'` |
| `eval_critic_temperature` | float | None | `0.0` |
| `eval_critic_max_workers` | int | `1` |
| `eval_critic_max_retries` | int | `2` |
| `dataset_corpus_path` | str | None | `None` |
| `dataset_split` | str | None | `None` |
| `dataset_question_field` | str | `'question'` |
| `dataset_ground_truth_field` | str | `'ground_truth'` |
| `dataset_context_field` | str | `'context'` |
| `dataset_metadata_field` | str | `'metadata'` |
| `dataset_license` | str | None | `None` |
| `dataset_research_only` | bool | `False` |
| `ragas_enabled` | bool | `True` |
| `ragas_metrics` | tuple | `('faithfulness', 'answer_relevancy', ...` |
| `custom_metrics_enabled` | bool | `True` |
| `mlflow_tracing_enabled` | bool | `False` |
| `run_results_dir` | str | None | `None` |
| `mlflow_scorers` | tuple | `()` |
| `mlflow_code_scorers` | tuple | `('gold_doc_hit', 'gold_doc_recall', '...` |
| `mlflow_eval_dataset_enabled` | bool | `False` |
| `prompt_template` | str | `'concise'` |
| `reranker_model` | str | None | `None` |
| `reranker_top_k` | int | `3` |
| `llm_answer_strip_mode` | Literal | `'tags_only'` |
| `llm_answer_value_fallback` | bool | `True` |
| `retrieval_strategy` | str | `'similarity'` |
| `retrieval_fetch_k` | int | None | `None` |
| `retrieval_mmr_lambda` | float | `0.5` |
| `retrieval_hybrid_alpha` | float | `0.5` |
| `retrieval_use_hyde` | bool | `False` |
| `retrieval_multihop` | bool | `False` |
| `retrieval_multihop_rounds` | int | `1` |
| `retrieval_mode` | str | `'retrieval'` |
| `custom_retrieval_metrics_mode` | str | `'heuristic'` |
| `semantic_breakpoint_type` | str | `'percentile'` |
| `semantic_breakpoint_amount` | int | `95` |
| `vector_db_backend` | str | `'chroma'` |
| `lancedb_path` | str | `'.lancedb'` |
| `benchmark_stage` | str | `'all'` |
| `rag_system_adapter` | str | `'internal'` |
| `rag_adapter_accepts` | str | `''` |
| `rag_http_endpoint_url` | str | None | `None` |
| `rag_http_timeout_seconds` | float | `60.0` |
| `rag_http_answer_field` | str | `'answer'` |
| `rag_http_contexts_field` | str | `'contexts'` |
| `rag_http_metadata_field` | str | `'metadata'` |
| `rag_http_timings_field` | str | `'timings'` |
| `rag_http_headers` | str | None | `None` |
| `rag_http_auth_header` | str | None | `None` |
| `rag_http_auth_value` | str | None | `None` |
| `parser_adapter` | str | `''` |
| `parser_version` | str | None | `None` |
| `parser_adapter_modules` | tuple | `()` |
| `parser_http_endpoint_url` | str | None | `None` |
| `parser_http_model` | str | `''` |
| `parser_http_prompt` | str | `''` |
| `parser_http_timeout_seconds` | float | `60.0` |
| `parser_http_headers` | str | None | `None` |
| `parser_plugin_module` | str | None | `None` |
| `parser_plugin_attribute` | str | None | `None` |
| `corpus_parser` | str | `''` |
| `mcp_transport` | str | `'stdio'` |
| `mcp_server_url` | str | None | `None` |
| `mcp_command` | str | None | `None` |
| `mcp_args_json` | str | None | `None` |
| `mcp_env_vars` | str | `''` |
| `mcp_http_headers_json` | str | None | `None` |
| `mcp_tool_name` | str | `'search'` |
| `mcp_question_argument` | str | `'query'` |
| `mcp_top_k_argument` | str | None | `'top_k'` |
| `mcp_tool_arguments_json` | str | None | `None` |
| `mcp_result_mode` | str | `'context'` |
| `mcp_result_field` | str | None | `None` |
| `mcp_timeout_seconds` | float | `60.0` |
| `mcp_execution_mode` | str | `'fixed'` |
| `mcp_allowed_tools_json` | str | None | `None` |
| `mcp_max_agent_rounds` | int | `4` |
| `mcp_agent_tool_result_char_budget` | int | `0` |
| `mcp_max_retries` | int | `1` |
| `mcp_retry_backoff_seconds` | float | `0.25` |
| `mcp_continue_on_error` | bool | `True` |
| `mcp_corpus_path` | str | None | `None` |
| `mcp_enforce_fairness` | bool | `True` |
| `enterprise_rag_blueprint_path` | str | None | `None` |
| `enterprise_rag_mcp_transport` | str | `'inprocess'` |
| `enterprise_rag_mcp_endpoint_url` | str | None | `None` |
| `enterprise_rag_mcp_enabled` | bool | `True` |
| `enterprise_rag_mcp_retrieval` | str | `'context'` |
| `enterprise_rag_mcp_decline_judge` | bool | `False` |
| `enterprise_rag_mcp_roles` | str | `'General'` |
| `enterprise_rag_mcp_subject` | str | `'benchmark'` |
| `enterprise_rag_mcp_prompt_key` | str | `'rag_source'` |
| `enterprise_rag_mcp_used_model` | str | None | `None` |
| `enterprise_rag_mcp_timeout_seconds` | float | `120.0` |
| `enterprise_rag_mcp_index_corpus` | bool | `True` |
| `enterprise_rag_mcp_apply_settings` | bool | `True` |
| `enterprise_rag_mcp_query_refinement` | bool | `True` |
| `enterprise_rag_mcp_guardrails` | bool | `True` |
| `enterprise_rag_mcp_llm_api_key_env` | str | None | `None` |
| `rag_managed_base_url` | str | None | `None` |
| `rag_managed_api_key_env` | str | `'RAG_MANAGED_API_KEY'` |
| `rag_managed_request_timeout_seconds` | float | `60.0` |
| `rag_managed_poll_interval_seconds` | float | `2.0` |
| `rag_managed_poll_timeout_seconds` | float | `1800.0` |
| `rag_managed_reuse_resources` | bool | `True` |
| `rag_managed_cleanup` | bool | `False` |
| `rag_managed_dataset_prefix` | str | `'benchmark'` |
| `rag_managed_options_json` | str | None | `None` |
| `experiment_metadata_json` | str | None | `None` |
| `system_provenance_json` | str | None | `None` |
| `ingestion_method` | str | None | `None` |
| `ingestion_options_json` | str | None | `None` |
| `retrieval_candidate_k` | int | `1024` |
| `retrieval_similarity_threshold` | float | `0.2` |
| `retrieval_vector_similarity_weight` | float | `0.3` |
| `retrieval_keyword_enabled` | bool | `False` |
| `generation_context_k` | int | `6` |
| `generation_temperature` | float | `0.1` |
| `generation_top_p` | float | `0.3` |
| `generation_presence_penalty` | float | `0.4` |
| `generation_frequency_penalty` | float | `0.7` |
| `llm_performance_enabled` | bool | `False` |
| `llm_performance_call_counts` | tuple | `(1, 3, 6, 10)` |
| `llm_performance_warmup` | bool | `True` |
| `llm_performance_timeout_seconds` | float | `60.0` |
| `llm_performance_source` | str | `'generation'` |
