# AI501 on OpenShift 5 / OpenShift AI 3.6: list of changes

Running list for the announcement (short message + detailed thread reply). Branch `ocp5-rhoai36` in all repos.
Engineering details, gotchas and open items live in `MIGRATION-OCP5-RHOAI36.md`.

## Headlines (for the short message)

- AI501 now runs on **OpenShift 5.0.6 + OpenShift AI 3.6**.
- **Llama Stack is gone from Canopy** (RAG, observability, guardrails, agents, on-prem and model optimization chapters). OGX stays enabled only for the Gen AI Playground.
- **RAG** uses Milvus directly with a **shared embedding model** served by OpenShift AI.
- **Guardrails** run through NeMo's own API, now checking both input and output.
- **Agents** use LangGraph with MCP adapters, and the chapter introduces the **MCP Gateway**.
- **MinIO → S4**; **EvalHub** enabled; newer **Docling**; models served as **LLMInferenceService** (TLS).

## Platform (deploy-lab)

- OpenShift 5.0.6, OpenShift AI 3.6.0 (DataScienceCluster v3).
- Models moved to `LLMInferenceService` with TLS on (`llama-32`, `llama-32-fp8`, `tinyllama-1b-cpu`); apps updated for HTTPS.
- Llama 3.2 context raised 20k → 32k (fixes `context_length_exceeded` in the Playground with RAG).
- New shared embedding model `all-minilm-l6-v2` (Red Hat modelcar) in `ai501`.
- Docling: `0.7.0` → `1.41` (GPU), renamed to `docling` (`http://docling.ai501.svc.cluster.local:5001`), new `/v1` API, tuned so a whole class can convert at once.
- MinIO replaced by **S4** (Loki, guardrail models, student namespaces).
- **EvalHub** enabled for all users.
- **Red Hat Connectivity Link** installed (needed by LLMInferenceService; also provides MCP Gateway).
- MCP Gateway support: new Python weather MCP server (Streamable HTTP + SSE), `ReferenceGrant` so student gateways can reach it, students may create gateways in their own namespaces.
- Community plugins: **Brewet** registered in the 3.6 dashboard.
- MaaS usage dashboards: user and group capture turned on (`MaasTenantConfig` telemetry), so **My Usage** and the admin **Usage** tab show per-user data.
- Keycloak (RHBK 26.6): the MCP calendar realm adds `mcp-client` to the token audience, required for token introspection (fixes the secured MCP server notebook in chapter 8).
- CPU models (chapter 9 TinyLlama, chapter 12 socratic model) use the **vLLM CPU runtime that ships with OpenShift AI**; the custom CPU runtime is gone.
- **Models-as-a-Service from OpenShift AI** replaces LiteMaaS (chapter 11): the platform publishes Llama 3.2 and Llama 3.2 FP8 through the MaaS gateway; participants request their own subscription through GitOps, create API keys, hit a token budget, and connect Canopy (backend `canopy-be:0.36` takes the key from a Secret).
- Chapter 12: participants **publish their fine-tuned model through MaaS** with GitOps (`maas-model` chart, vLLM on CPU) and Canopy's Socratic tutor calls it through the gateway; no more LiteMaaS or Llama Stack.
- New extra credit in chapter 4: **benchmarks with EvalHub** (Develop & train → Evaluations) vs your own MLflow evaluations; participants can start evaluations from the dashboard.
- Dashboard: **MCP servers** page enabled (`mcpCatalog`, `mcpRegistry` in OdhDashboardConfig).
- **AI501 MCP catalog**: the Redwood Calendar MCP server is published in the OpenShift AI MCP catalog (`mcp-catalog-sources`), so students can deploy it from the dashboard.
- Chapter 8: students deploy the calendar MCP server **from the MCP catalog** in canopy (University IT publishes it, the Canopy team runs it), then calendar + MCP Gateway go to **test and prod** via GitOps. The server is now `canopy-calendar-mcp-server` (was `canopy-mcp-calendar-mcp-server`).
- Keycloak from a catalog snapshot (not in the OCP 5 catalog); local `admin` user (htpasswd).
- Operator versions pinned (manual install plans + approver job); Helm 4 compatible.
- MLflow and NeMo Guardrails use the OpenShift AI default images; prompt-tracker removed.
- GPU prep lives in `cluster-prep/` (NVIDIA driver 620.70.10, DCGM exporter pinned so GPU metrics work).
- Pipeline runs in `userN-toolings` are pruned every 6 hours (last 5 kept), so their 1Gi workspace volumes don't pile up.
- Fixes: OpenTelemetry operator restart so it detects cert-manager; console plugins (Pipelines, GitOps) enabled.

## Course content (lab-instructions, experiments, backend)

- **Chapter 3:** wording no longer mentions Llama Stack; Canopy UI image `0.13`.
- **Guardrails naming:** the backend config block `shields:` (Llama Stack's term) is now **`guardrails:`** in the backend and in chapters 7–12 (the old name still works). Spikee options are `guardrails_enabled` / `guardrails_disabled`.
- **Chapter 5, RAG:**
  - Milvus + `pymilvus` + the shared embedding model replace Llama Stack.
  - Notebook `4-using-ogx` → `4-serving-embeddings` (served embeddings, chunk text in Milvus, aliases).
  - Ingestion pipeline does chunking/embedding itself, `latest` is a real Milvus alias (test), prod pinned to its collection.
  - New pipeline parameters (`milvus_uri`, `prod_milvus_uri`, `embedding_endpoint`); Docling `/v1` API.
- **Chapter 6, Observability:** Llama Stack telemetry and token dashboard steps removed; configs updated.
- **Chapter 7, Guardrails:**
  - "Llama Stack integration" → "Canopy integration": the backend sends chat through NeMo, which calls the model and applies input **and** output rails.
  - NeMo chart fixed for 3.6 (HTTPS model, new classifier config); spikee target renamed `nemo_guardrails.py`.
- **Chapter 8, Agents:**
  - LangGraph + `langchain-mcp-adapters` replace Llama Stack's Responses API (vLLM's Responses API ignores MCP bindings for Llama 3.2).
  - Notebooks 1–4 updated; "Agentic Llamas" → "Agentic Frameworks", notebook → `4-langgraph-agents`.
  - **MCP Gateway** introduced in "Take agents to prod": why → try it in canopy → GitOps in test; new notebook `5-mcp-gateway.ipynb` points an agent at the gateway (tools become `calendar_*`, `weather_*`); the student assistant uses weather to schedule outdoor activities, and the course now explains application-native tools vs MCP tools.
  - New extra credit page: **Frameworks vs Harnesses** (framing; activity coming).
- **Chapter 9, On-prem:** Canopy calls TinyLlama directly (`http://tinyllama-predictor:8080/v1`) instead of through Llama Stack; the guardrails are pointed at TinyLlama too (their LLM judge stays on Llama 3.2).
- **Chapter 10, Model optimization:** Canopy calls the FP8 model directly (`llama-32-fp8` LLMInferenceService, HTTPS); test/prod configs updated through GitOps, including the guardrails' model; snippets match chapters 5 and 8.
- **Chapter 4:** students set up the **Brewet** community plugin while the eval pipeline runs and read the GuideLLM reports there.
- **Chapter 5:** syllabi are uploaded with Brewet; the S4 bucket notification steps match the new S4 UI.
- **Chapter 7:** new extra credit **Red-Teaming with Garak** (EvalHub's Garak scans + interactive demo).
- **Chapter 9:** the new 5-step model deployment wizard.
- **Chapter 11:** RHOAI MaaS pages (Gen AI studio > API keys, subscriptions, 90-day key expiry), **See your own usage** (My Usage tab) and a new extra credit **MaaS Under the Hood** (follow one request, "who said no?").
- **Screenshots** refreshed in chapters 2-12; every extra credit marked 🤓.
- New closing section **Field Trips**: Community Plugins, AI Quickstarts, Field Manuals, Sardeenz.
- **Campus Setup** follows the OpenShift 5 / RHOAI 3.6 install; the AI501 syllabus (RDU website) no longer lists Llama Stack.

## Pipelines and charts (genaiops-helmcharts)

- New chart **`mcp-gateway`**.
- Eval pipeline: MLflow URL fixed (`/mlflow`); Tekton tasks now **fail when the KFP run fails** (eval and doc ingestion).
- Doc-ingestion pipeline: the `commit-changes` step no longer fails with `invalid upstream 'origin/main'` (it now rebases onto `FETCH_HEAD`).
- Doc ingestion pipeline: Milvus parameters instead of Llama Stack URLs.
- S4 chart: changing the bucket list now syncs and creates buckets without a manual hard refresh.
- Milvus chart: README and logo.
- NeMo chart 0.0.5 (model NeMo calls is now a value: `llm`, `judge`), Grafana 0.0.12, S4 1.0.1, Milvus 1.0.1, calendar MCP chart 1.0.6 (`mcp` repo; the MCP server is now an `MCPServer` resource and shows in the dashboard's MCP servers page).
- NeMo chart **0.0.7**: `passthrough: true` (the app's own messages go to the model; TinyLlama answered empty through NeMo's own prompt).
- Grafana **0.0.14**: dashboards use `folderRef` (no duplicate folder, app Healthy); Canopy UI panels query the metrics the UI exports.
- S4 **1.0.3**: S4 0.6.0 candidate with native bucket notifications (one pipeline run per upload instead of two).
- Eval pipeline 0.0.16: `llmEndpoint` points at the Llama 3.2 LLMInferenceService.

- **Collection promotion PR** (canopy-evals-pipeline 0.0.22, doc-ingestion 0.0.12, based on PR #46 by David):
  chapter 5 turns on `collectionPromotion` in the evaluation pipeline. When new documents pass the evals in test,
  the `promote-collection-to-prod` task raises a PR in the student's `genaiops-gitops` that points prod at the new
  collection; the student checks the eval results and merges. Runs started by prompts, eval tests or config
  changes skip it (prompts keep their own prompt-promotion pipeline). lab-runner 0.0.15 does the same in ch5.

- **Faster, steadier evaluation runs**: the evals pipeline uses MLflow from the RHOAI 3.6 branch and caps the LLM
  judges (answer length and a 60 s timeout), so one long judge answer no longer holds a run for 10+ minutes.

## Images

| Image | Tag | What |
|---|---|---|
| `quay.io/rhoai-genaiops/canopy-be` | `0.35` | backend without Llama Stack, MCP Gateway support, `guardrails:` config, calendar MCP server `canopy-calendar-mcp-server` |
| `quay.io/rhoai-genaiops/canopy-ui` | `0.13` | removes a leftover Llama Stack "shield violation" handler |
| `quay.io/rhoai-genaiops/codeserver` | `0.10` | workbench with `langchain-mcp-adapters` |
| `quay.io/rhoai-genaiops/calendar-mcp-server` | `v4` | Streamable HTTP + SSE |
| `quay.io/rhoai-genaiops/mcp-weather` | `0.1` | new Python weather MCP server |
| `ghcr.io/docling-project/docling-serve-cu128` | `v1.41.0` | Docling |
| `quay.io/ckavili/brewet` | `0.1.2-rhoai36` | Brewet frontend rebuilt for 3.6 |
| `quay.io/rhoai-genaiops/s4` | `0.6.0-dev-83f880e` | mirror of upstream S4 `dev` (0.6.0 candidate) until 0.6.0 is released |
| `quay.io/rhoai-genaiops/rdu-website` | `0.0.3` | AI501 syllabus without Llama Stack |
| `quay.io/rhoai-genaiops/lab-runner` | `0.0.14` | fast-forward runner for the new chapters (no Llama Stack, RHOAI MaaS, MCP Gateway); 0.0.10 puts the evals webhook on `genaiops-gitops`, 0.0.11 fixes the MLflow URL (`/mlflow` path), 0.0.12 the image permissions (helm cache), 0.0.13 waits for the S4 documents bucket, 0.0.14 names the NeMo release like the docs |

## Lab runner (fast-forward)

- Rewritten for the new chapters: Milvus + shared embedding model (5), NeMo Guardrails in canopy/test/prod (7), calendar MCP server + MCP Gateway (8), TinyLlama on the product CPU runtime (9), FP8 (10), **RHOAI MaaS** subscriptions, keys and sealed secret (11), Socratic tutor through MaaS (12, after the notebooks).
- Chapter 4: the evals webhook is created on `genaiops-gitops` (it was on `backend`, so the evaluation pipeline never started on config pushes).
- Charts from `main` by default (`LAB_RUNNER_CHARTS_REF` to test a branch).

## Automation (rhpds/ai501-genaiops-automation)

- `ocp4_workload_ai501_deploy_lab_ref` to pick the deploy-lab branch; Helm 4; longer waits; operator freeze;
  NVIDIA driver and DCGM pins; OpenTelemetry restart.

## Fresh-cluster walkthrough (2026-12-31)

- A student run through all chapters (1-12, extra credits included, Garak skipped) on a fresh cluster works end to
  end. Small instruction fixes: token visualizer now prefilled, Form view sections, eval dataset per project,
  workbench resource wording, MaaS under-the-hood output.
- Known limit: the 3B model often doesn't finish the Student Assistant's multi-step flows (the docs say so).

## Still to come / known gaps

- S4: the course runs a mirror of the S4 0.6.0 candidate (`quay.io/rhoai-genaiops/s4:0.6.0-dev-83f880e`) for native bucket
  notifications; back to the upstream image when 0.6.0 is released.
- Brewet: the bucket notification in chapter 5 still uses the S4 UI until Brewet supports notifications; the
  frontend image is rebuilt for the 3.6 proxy path until upstream supports it.
- Console Helm catalog shows the new charts only after `ocp5-rhoai36` is merged to `main`.
- MCP Gateway per-tool security (chapter 8 step 6).
- Student Assistant (chapter 8) is unreliable with Llama 3.2 3B: it often stops after the first tool call.
- Rollout: deploy-lab release → automation release → agnosticv bump → merge to `main`.
