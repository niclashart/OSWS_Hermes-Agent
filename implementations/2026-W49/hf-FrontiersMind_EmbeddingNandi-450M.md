---
paper: hf-FrontiersMind_EmbeddingNandi-450M
week: 2026-W49
rag-nimbf: {verdict: partial, ref: main@628bf0f}
blueprint: {verdict: missing, ref: feat/mcp-integration@8d6aa7c}
---
# EmbeddingNandi-450M / EmbeddingNandi-150M — trust_remote_code support in RAG-NIMBF

*(shared proposal for both Nandi models — same gap, same fix)*

## Why — evidence
> "Mean task scores on MTEB(eng, v2) (41 tasks), MTEB(Code, v1) (12 tasks) and MTEB(Indic, v1) (20 tasks). We re-evaluated every model in this table ourselves with the same code, the open-source MTEB library" — EmbeddingNandi-450M average **74.22** vs Qwen3-Embedding-0.6B 69.69, EmbeddingGemma 2 71.40; MTEB(Indic, v1) retrieval 90.89 vs Qwen3 78.25. (HF model card, Benchmark Results)

> "EmbeddingNandi-150M ... Average **71.99**; UltraBERT-Embed-150M: 60.90" (HF model card)

Both models load via sentence-transformers **only with `trust_remote_code=True`** (custom architecture `NandiEncoderModel`). Links: https://huggingface.co/FrontiersMind/EmbeddingNandi-450M · https://huggingface.co/FrontiersMind/EmbeddingNandi-150M

## Existence check
| repo | ref@sha | verdict | evidence | commands run |
|---|---|---|---|---|
| RAG-NIMBF | main@628bf0f | partial | `benchmark/embedding.py:259-262` calls `HuggingFaceEmbeddings(model_name=model_name)` with no `model_kwargs`; `git grep -n "trust_remote_code\|model_kwargs" main -- "benchmark/*.py"` → no hits. Custom-architecture models fail to load; slot value `huggingface:FrontiersMind/EmbeddingNandi-450M` is therefore unusable despite being listed as supported. | `git grep -n -i "huggingface:" main -- "*.py" "*.yaml"`; `git show main:benchmark/embedding.py`; `git grep -n "trust_remote_code\|model_kwargs" main -- "benchmark/*.py"` |
| Enterprise_RAG_Blueprint | feat/mcp-integration@8d6aa7c | missing | Embeddings are Ollama-only: `chain/retriever.py:3,190` and `loader/vector_store.py:5,25` use `OllamaEmbeddings`; `EMBEDDING_SOURCE` comment says `"ollama" or "openai"`; no HF backend (`git grep -n "OllamaEmbeddings" ...` → only Ollama paths). Not proposed here: the production system runs models through Ollama; benchmarking the Nandi models is a RAG-NIMBF concern. | `git grep -n -i "embed\|OllamaEmbeddings" feat/mcp-integration -- "loader/vector_store.py" "chain/retriever.py"`; `git show feat/mcp-integration:loader/vector_store.py` |

## Proposal: RAG-NIMBF
### Design
- One axis of `benchmark/embedding.py::get_embedding_model` gains an opt-in flag: env var
  `EMBEDDING_TRUST_REMOTE_CODE` (`1/true/yes`). When set, the HuggingFace backend passes
  `model_kwargs={"trust_remote_code": True}` to `HuggingFaceEmbeddings`. Default off — behaviour
  of all existing configs unchanged (env-driven, consistent with `EMBEDDING_MAX_TEXT_CHARS`).
- Data flow: `config.py` → `get_embedding_model()` → `langchain_huggingface.HuggingFaceEmbeddings`.
  No config-schema change needed (env override, like other embedding hardening knobs).
- After this, the experiment is a plain one-axis Embedding variant:
  `embedding_models: [nomic-embed-text:latest, huggingface:FrontiersMind/EmbeddingNandi-450M]`
  (150M likewise). Run with `EMBEDDING_TRUST_REMOTE_CODE=1`.
- Caveat to record in the hypothesis: RAG-NIMBF chunk sizes (≈1000 tokens) do not exercise the
  32K/16K long-context window; the expected gain concentrates on multilingual (Indic) queries.

#### MODIFY `benchmark/embedding.py`
```diff
--- a/benchmark/embedding.py
+++ b/benchmark/embedding.py
@@ -259,7 +259,12 @@ def get_embedding_model(
     if provider == "huggingface":
         from langchain_huggingface import HuggingFaceEmbeddings
 
-        return HuggingFaceEmbeddings(model_name=model_name)
+        kwargs: dict = {"model_name": model_name}
+        # Opt-in for models with custom architectures (e.g. NandiEncoderModel),
+        # which sentence-transformers refuses to load without this flag.
+        if os.getenv("EMBEDDING_TRUST_REMOTE_CODE", "").lower() in ("1", "true", "yes"):
+            kwargs["model_kwargs"] = {"trust_remote_code": True}
+        return HuggingFaceEmbeddings(**kwargs)
 
     raise ValueError(
         f"Unknown embedding provider '{provider}'. Supported: 'ollama', 'huggingface'."
```
(`os` is already imported at the top of the file.)

#### MODIFY `tests/test_embedding.py`
```diff
--- a/tests/test_embedding.py
+++ b/tests/test_embedding.py
@@ class TestGetEmbeddingModelHuggingFace:
 class TestGetEmbeddingModelHuggingFace:
     @patch("langchain_huggingface.HuggingFaceEmbeddings")
     def test_returns_hf_embeddings(self, mock_hf_cls):
@@ -315,3 +315,19 @@ class TestGetEmbeddingModelHuggingFace:
     def test_unknown_provider_raises(self):
         with pytest.raises(ValueError, match="Unknown embedding provider 'openai'"):
             get_embedding_model("test", "http://localhost", provider="openai")
+
+    @patch("langchain_huggingface.HuggingFaceEmbeddings")
+    def test_trust_remote_code_opt_in(self, mock_hf_cls, monkeypatch):
+        mock_hf_cls.return_value = MagicMock()
+        monkeypatch.setenv("EMBEDDING_TRUST_REMOTE_CODE", "1")
+        get_embedding_model("FrontiersMind/EmbeddingNandi-450M", "", provider="huggingface")
+        mock_hf_cls.assert_called_once_with(
+            model_name="FrontiersMind/EmbeddingNandi-450M",
+            model_kwargs={"trust_remote_code": True},
+        )
+
+    @patch("langchain_huggingface.HuggingFaceEmbeddings")
+    def test_trust_remote_code_default_off(self, mock_hf_cls, monkeypatch):
+        monkeypatch.delenv("EMBEDDING_TRUST_REMOTE_CODE", raising=False)
+        get_embedding_model("BAAI/bge-small-en-v1.5", "", provider="huggingface")
+        mock_hf_cls.assert_called_once_with(model_name="BAAI/bge-small-en-v1.5")
```

### Setup
`experiments/` snippet (one axis changed; rest single-valued):
```yaml
matrix:
  embedding_models:
    - nomic-embed-text:latest        # baseline
    - huggingface:FrontiersMind/EmbeddingNandi-450M
    - huggingface:FrontiersMind/EmbeddingNandi-150M
```
Env: `EMBEDDING_TRUST_REMOTE_CODE=1`. No new requirements (`langchain-huggingface` already used).

### Tests
See MODIFY above (`test_trust_remote_code_opt_in`, `test_trust_remote_code_default_off`),
following the existing `TestGetEmbeddingModelHuggingFace` patch style.

### Effort & risks
**S** (~10 lines + tests). Risks: `trust_remote_code=True` executes model-author code — acceptable
for benchmark runs, must never become the default; Nandi's `encode_query`/`encode_document` task
prompts are applied by the model itself, but `HuggingFaceEmbeddings` calls the plain
`SentenceTransformer.encode` without prompt — multilingual scores may land below card numbers
(documented limitation of the axis value, not of the flag).
