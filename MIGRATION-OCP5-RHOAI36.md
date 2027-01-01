# Migration: OpenShift 4.20 / RHOAI 3.4 → OpenShift 5 / RHOAI 3.6

Working branch: `ocp5-rhoai36`. Test cluster: OCP 5.0.4, RHOAI 3.6.0.

Status: `install.sh` deploys the whole lab cleanly on OCP 5 / RHOAI 3.6. All
models serve and the lab apps work end to end. **Next phase:** go through the
course exercises and fix what is still broken (see the tracking tables below).

---

## 1. What changed in deploy-lab (done)

### Platform / operators (`operators/`)
- RHOAI channel `stable-3.4` → `stable-3.6`.
- Logging + Loki `stable-6.2` → `stable-6.7` (only channel on OCP 5).
- **Keycloak (rhbk-operator) is not in the OCP 5 `redhat-operators` catalog.** It is
  installed from the RHDP 4.22 catalog snapshot (`operators/values.yaml` → `keycloak.catalogImage`).
- **Red Hat Connectivity Link (RHCL / Kuadrant) added.** RHOAI 3.6 needs it for
  LLMInferenceService models that appear in the dashboard (they get an
  HTTPRoute on `data-science-gateway` plus a Kuadrant `AuthPolicy`). It is also the
  base for Models-as-a-Service.
- Argo CD `ARGOCD_CLUSTER_CONFIG_NAMESPACES` now comes from the chart
  (`argocdClusterConfigNamespaces`, filled in by `install.sh`). Before, it was an
  `oc patch`, which conflicts with Helm 4 server-side apply on re-runs.

- **Operator versions are pinned.** All Subscriptions use `installPlanApproval: Manual`
  plus a `startingCSV` from `operators/values.yaml` → `pinnedOperators`. The
  `installplan-approver` hook job approves only the InstallPlans that install those exact CSVs,
  so OLM updates (e.g. RHOAI 3.6.0 → 3.6.1) stay unapproved and can't change a lab during a
  delivery. (During testing, Logging/Loki auto-updated 6.7.1 → 6.7.2 within hours.)
  **To bump an operator:** change its CSV in `pinnedOperators` and re-run `install.sh` (or
  `helm upgrade` the `ai501-base` release). The job approves the pending InstallPlan for the new
  CSV. If OLM has already moved past that version in the channel, approve the plan by hand
  (`oc get installplan -n <ns>`).

### RHOAI configuration (`toolings/`)
- DataScienceCluster rewritten for **DSC v3**: `modelregistry` became `aiHub`,
  `feastoperator` became `data.featureStore`, and `llamastackoperator` became
  **`ogx`**. `trainingoperator` is gone.
- RHOAI monitoring stack (Prometheus, OTel collector, Tempo) is only deployed when
  DSCI `spec.monitoring.metrics/traces.storage` is set. `install.sh` patches
  the operator-created DSCI.
- `fix-rhoai-monitoring` job removed. Its CA-bundle fix (RHOAIENG-49388) is not
  needed on 3.6. The collector memory bump (1Gi) moved to `install.sh`.
- Local htpasswd auth: added `admin` user with cluster-admin
  (`toolings/templates/oauth/`). The cluster login is htpasswd only.

### Lab content (`student-content/`)
- `cluster_domain` is detected by `install.sh` from the ingress config.
- **Models moved from InferenceService to LLMInferenceService** (`llama-32`,
  `llama-32-fp8`, `tinyllama-1b-cpu`). They use the RHOAI built-in vLLM presets
  (CUDA, and CPU for TinyLlama), so the custom ServingRuntimes are gone.
  - Endpoints are **HTTPS on port 8000**:
    `https://<name>-kserve-workload-svc.ai501.svc.cluster.local:8000`.
    The certificates are signed by the **OpenShift service CA**. In-cluster clients trust it
    with `SSL_CERT_FILE=/var/run/secrets/kubernetes.io/serviceaccount/service-ca.crt`.
  - Public Routes (`llama32-ai501`, `llama32-fp8-ai501`, `tinyllama-ai501`) use
    `reencrypt`, so their URLs are unchanged.
  - `llama-32-fp8` no longer uses `--dtype=half`. With vLLM 0.31 it produced
    garbage (`!!!!`); it now runs in the model's native bfloat16.
  - GPU models use `rolloutStrategy: maxSurge 0` (1 GPU per node, otherwise
    rollouts hang).
  - The CPU preset name is versioned: `values.yaml` → `llmisvcPresetPrefix: v3-6-0`
    (**update on every RHOAI upgrade**).
- Keycloak CRs moved from `k8s.keycloak.org/v2alpha1` (deprecated) to `v2beta1`.
- Keycloak `spec.ingress.enabled: false`. The operator's Ingress created a second, passthrough
  route for `sso.<domain>` serving the internal service-CA cert. Whichever route was created first
  won, so MCP calendar OAuth sometimes hit an untrusted certificate. Only the chart's reencrypt route remains.
- **EvalHub enabled for all users** (`student-content/templates/evalhub/`, `values.yaml` → `evalhub`): one
  multi-tenant `EvalHub` (`trustyai.opendatahub.io/v1`, SQLite, MLflow tracking) in `redhat-ods-applications`,
  with every `userN-canopy` labelled `evalhub.trustyai.opendatahub.io/tenant`. Providers: garak,
  lm-evaluation-harness, ragas. On RHOAI 3.6 the operator creates all RBAC and per-tenant setup, and the
  dashboard's `eval-hub-ui` reaches the API, so the RBAC, NetworkPolicy and image-patching workarounds from
  the rhai-features-workshop setup aren't needed. `garak-kfp` is left out (needs a pipeline server +
  object storage per tenant).
- Llama Stack RBAC: `llamastack.io/llamastackdistributions` became `ogx.io/ogxservers`.
- ModelRegistry: `oauthProxy` became `kubeRBACProxy`.
- MLflow: custom image override removed. Uses the RHOAI image (MLflow 3.17).
- NeMo Guardrails: custom image override (`hf_classifier_v13`) removed. Uses the RHOAI default.
- Image puller: Llama Stack 3.4 image replaced by the stock OGX core image, and the
  NeMo image replaced by the RHOAI default.
- `simple-chat`: points to the new HTTPS endpoints and trusts the service CA.
- GenAI playground config: `base_url` points to the new HTTPS endpoint.
- `calendar-api-init` job: pod affinity added. It shares a RWO PVC with
  `calendar-api`, and before this it only worked when both pods landed on the same node.
- `prompt-tracker` is no longer deployed (its templates were already fully commented out and are
  removed; the source stays in `prompt-tracker/`).
- Lab apps (`ai-orientation-app`, `exercise-app`, `prompt-tracker`): **no
  rebuild needed**. The orientation app reaches the models through the public Routes.
  exercise-app and prompt-tracker don't call the models.

---

## 2. Cluster prerequisites (provided by the lab automation, NOT install.sh)

Reference manifests and scripts are in [`cluster-prep/`](cluster-prep/README.md): GPU
machinesets, NFD/GPU operator, the driver pin, and the RHDP Keycloak cleanup.

- cert-manager operator.
- GPU nodes, tainted as the model definitions expect:
  - 2 × A10G (`g5.2xlarge`): taint `nvidia.com/gpu=g5:NoSchedule` (llama-32, llama-32-fp8)
  - 1 × T4 (`g4dn.2xlarge`): taint `nvidia.com/gpu=g4dn:NoSchedule` (docling)
- NFD and the NVIDIA GPU operator.
  - ⚠️ **On RHCOS 10 the GPU operator's default driver (595.91.07) crash-loops**
    (`modprobe i2c_core` fails; i2c is built into the RHEL 10 kernel). Fix: set the
    ClusterPolicy `driver.version: 620.70.10` (repository `nvcr.io/nvidia`, image
    `driver`). Tell the lab automation owners.
- Enough CPU: TinyLlama (CPU) requests 6 cores. The test cluster needed a 6th
  worker (`m5a.4xlarge`).
- `machineset.sh` in this repo sets taints like `NVIDIA-A10G-SHARED`, which do **not**
  match the `g5` / `g4dn` taints the lab uses.

---

## 3. Known gotchas
- If RHCL is installed **after** RHOAI, restart `llmisvc-controller-manager` in
  `redhat-ods-applications`. It caches "AuthPolicy CRD missing", and models
  stay `GatewayPreconditionNotMet`. (Not an issue on a fresh `install.sh` run.)
- Helm 4 uses server-side apply. Don't `oc patch` fields that a chart owns, or the next
  `helm upgrade` fails with a field conflict. Fixed so far: the GitOps subscription env (now a chart
  value) and the `user-workload-monitoring-config` alertmanager settings (now in `operators/templates/uwm.yaml`).
- **OpenTelemetry operator pods are restarted after install** (`install.sh` `restart_otel_operator`,
  automation role). The operator checks for cert-manager only when its pods start; on a fresh install that
  fails and sticks, so RHOAI's `data-science-collector` is rejected and RHOAI monitoring never becomes Ready.
  See RHOAI36-KNOWN-ISSUES.md #4. (An earlier `CERT_MANAGER_AVAILABILITY=1` attempt was ineffective and is removed.)
- GPU LLMInferenceServices use `rolloutStrategy: maxSurge 0 / maxUnavailable 1` (1 GPU per
  node). Side effect: their `Ready` condition turns True while the pod is still pulling the model
  image. Check the pods (`oc get pods -n ai501 -l kserve.io/component=workload`), not only
  the LLMInferenceService status. Routes have no backend until the pods are ready.
- The GitOps operator logs "object has been modified" / "already exists" errors and Argo CD pods
  crash-loop ("argocd-secret not found") for a few minutes while it creates 10 instances at once.
  This resolves by itself.
- The DSC shows `False` for components set to `Removed` and for optional KServe
  add-ons (confidential containers, wide-EP / LeaderWorkerSet). This is expected.

---

- **RHBK 26.6 introspection needs the client in the token audience** (2026-12-28): ch8 step 6 notebook
  (`6-mcp-servers-auth.ipynb`) failed at Step 3 with "unhandled errors in a TaskGroup". Keycloak logged
  `INTROSPECT_TOKEN_ERROR ... Client 'mcp-client' is not in the token audience`, so introspection returned
  `active=false` and mcp-server-auth answered 401. The realm only put the MCP server URL in `aud`. Fixed in
  `student-content/templates/keycloak/mcp-calendar-realm-import.yaml` with a second audience mapper on
  `mcp-client` (`included.client.audience: mcp-client`). A realm import doesn't update an existing realm,
  so existing clusters need the mapper added by hand (done on nd7zq with kcadm).

- **CPU vLLM: product runtime instead of the custom one** (2026-12-28): ch9 TinyLlama and ch12 socratic-model
  now use `vLLM CPU (x86) ServingRuntime for KServe` (vLLM 0.31). On CPU, `--gpu-memory-utilization` (default
  0.92) is the share of the pod's memory reserved at startup; with an 8 GiB limit only ~6.3 GiB is free, so
  vLLM refuses to start. Students add `--max-model-len=2048 --gpu-memory-utilization=0.5` (tested on nd7zq:
  Ready, 0.45 GiB KV cache = 21.5k tokens, chat OK). Don't use `VLLM_CPU_KVCACHE_SPACE` (GiB; 8 = OOM). The
  served model name is the deployment name (`{{.Name}}`). Custom `vllm-cpu-template` removed from deploy-lab
  (and from nd7zq); the image-puller pre-pulls the product image; lab-runner uses the product runtime spec.
  - [x] Screenshots: ch9 `tiny-deploy.png`, `tiny-review.png`; ch12 `model-deployment.png`, `custom-args.png`.  _(done 2026-12-29 (new 5-step wizard shots))_
  - [x] ch12 not tested with the product runtime (Qwen2-0.5B, same arguments).  _(done (socratic-model on the CPU runtime via maas-model, tested on sjwz6))_

- **Tekton pipelines: a fresh 1Gi volume per run** (2026-12-28, genaiops-helmcharts `0bec04b`): evals 0.0.15,
  prompt promotion 0.0.2, doc ingestion 0.0.11 bind `shared-workspace` with a `volumeClaimTemplate` instead
  of one shared PVC (overlapping runs raced on the same checkout: "remote origin already exists", which
  also broke `tool-unit-tests`). Nothing relies on files surviving between runs (git-clone uses
  DELETE_EXISTING=true; results go to S3/MLflow). **If this causes trouble** (slow run starts while the EBS
  volume is created, EBS attach limits on nodes, volumes piling up until PipelineRuns are pruned):
  revert that commit to go back to the shared PVCs. The ch4 webhook now subscribes to
  `prompt_version.created` only, so a new prompt starts one run instead of two.

- **user2 walkthrough on nd7zq (2026-12-28), chapters 1-11 pass.** Open items it found:
  - [ ] KFP: the 3.6 pipeline server API rejects the name "Document Ingestion" (lowercase only);
        check the dashboard import form in `5-grounded-ai/6-populate-test-and-prod.md` step 4.
  - [ ] CPU capacity: with 2 active users the 3 CPU workers were at 93-99% of requests (shared ai501
        pieces: TinyLlama 6 cores, two detectors 4 each, Docling 4); student TinyLlama (3 CPU) stays Pending.
        Review the CPU worker sizing in the lab automation for a full class.
  - [ ] Workbench SA sometimes misses its `elyra-pipelines-<name>` RoleBinding until the Notebook is
        reconciled, so the ch4 KFP submit gets 403.
  - [x] Grafana app shows Degraded (GrafanaFolder UID condition); set an explicit folder UID in the chart.  _(done: canopy-grafana 0.0.13 `folderRef` (one folder, Healthy, verified on nkb7n 2026-12-30))_
  - [ ] Before the merge, students get pre-migration content: Gitea mirrors GitHub `main`, the
        ApplicationSets default chart revisions to `main`, the console Helm catalogs serve `main`.
  - Fixed after the walkthrough: ch11 page 4 (canopy summaries through NeMo -> MaaS), page 5 (own test
    subscription so GuideLLM doesn't eat the canopy budget; NeMo in test through MaaS), ch10 evaluation
    notebook FP8 URL, 5-mcp-gateway schedule loop, ch8 intro weather prompt, sealed-secrets target_revision,
    `oc get applications.argoproj.io` (RHOAI 3.6 adds `applications.app.k8s.io`; `pipelines` also clashes
    with `pipelines.kubeflow.org`).

- **EvalHub extra credit in ch4 201** (2026-12-28, tested as user2 on nd7zq): `4-extra-credit-evalhub.md`
  introduces EvalHub (evaluation service with ready benchmarks and collections from LM Evaluation Harness,
  RAGAS and Garak; you can also bring your own datasets and collections) and runs `arc_easy` with 10 examples
  against `https://llama32-ai501.<domain>/v1`, parameters `{"tokenizer": "unsloth/Llama-3.2-3B-Instruct",
  "num_examples": 10}` (42 s, acc 0.8 / acc_norm 0.7). The dashboard form requires an MLflow
  experiment (students create `evalhub-benchmarks`); EvalHub then also stores the scores as an MLflow run
  with metrics (no traces). UI path: single benchmark -> Basic science Q&A -> Other (External endpoint). deploy-lab: `evalhub/user-rolebindings.yaml` (users couldn't create
  evaluations). Product issues in RHOAI36-KNOWN-ISSUES.md 8-9.
  - [x] Screenshots for the EvalHub page; check the exact dashboard field names against the page.  _(done)_

## 4. TODO: side tasks

### Image rebuilds (needed before testing chapters 5–8 end to end)
- [x] **Backend image: `quay.io/rhoai-genaiops/canopy-be:0.32`** (pushed 2026-12-27, digest `sha256:f11e8314429d…`),
      built from `backend` branch `ocp5-rhoai36` (`app/Containerfile`); `backend/chart/templates/deployment.yaml`
      now points to it. **Not `0.31`: that tag already existed on Quay (pushed 2026-06-03) and was left untouched.**
      Contains chapters 5–8 changes (Milvus RAG, NeMo shields, LangGraph + MCP adapters); no `llama-stack-client`.
      Smoke-tested (app and new libraries import).
- [x] **Workbench image: `quay.io/rhoai-genaiops/codeserver:0.10`** (also tagged `10`, same digest; references use `0.10`) (pushed 2026-12-27, digest `sha256:89e8773d04ee…`),
      from `deploy-lab/custom-codeserver` with `langchain-mcp-adapters==0.1.14` added to
      **`frozen-requirements.txt`** (the Containerfile installs that file with `--no-deps`, not `requirements.txt`).
      Tag `10` as requested (existing tags follow `0.x`; retag to `0.10` if that was meant).
      `toolings/templates/custom-workbench/imagestream.yaml` adds tag `'10'` as the recommended (default) version and
      keeps `'0.9'` so existing workbenches keep working; the image puller pre-pulls `codeserver:10`.
      Smoke-tested (notebook libraries, helm, kubeseal, code-server present).
- How they were built (local podman storage is corrupted and the Mac is arm64 without x86 emulation): OpenShift
  binary Docker builds on the cluster (native amd64), then `skopeo copy` from the internal registry route to Quay
  inside the podman machine with the local Quay login. Tags were checked to be free right before each push.
- [ ] Workbench image follow-ups: it still uses the **old base image digest** (pick the RHOAI 3.6 code-server
      base and re-check `frozen-requirements.txt` against it); drop `llama-stack`/`llama-stack-client` once
      chapters 9–12 are migrated; the `%pip install langchain-mcp-adapters` cell in
      `experiments/8-agents/4-langgraph-agents.ipynb` is now a no-op on `codeserver:10` and can be removed once no
      cluster uses `0.9`.

### Other
- [x] **`shields` → `guardrails`** (2026-12-27): backend config block and feature flag renamed (`canopy-be:0.34`); an
      enabled legacy `shields:` block still wins over the chart's disabled default `guardrails:` block (schema keeps
      `shields` as a deprecated alias). Chapters 7–12 snippets, spikee options (`guardrails_enabled`/`_disabled`, so
      the results file is `results_nemo_guardrails-guardrails_enabled_*`), frontend dead `shield_violation` handler
      removed (`canopy-ui:0.13`, chapter 3 tags updated). Tested `/summarization/chat` with both config styles against
      NeMo. Left alone: `llama-stack-operator-instance` chart (real Llama Stack shields; goes with chapters 11–12).
- [x] **Docling 1.41 on the g4dn GPU** (2026-12-27): `docling-serve-cu124:v0.7.0` → `docling-serve-cu128:v1.41.0`
      (newest GPU build; no RHOAI Docling image exists). Renamed `docling-v0-7-0-predictor` → **`docling`**
      (`http://docling.ai501.svc.cluster.local:5001`; not `docling-serve`, whose service-link env vars would clash with
      `DOCLING_SERVE_*`; `enableServiceLinks: false`). API 1.x: `/v1alpha/*` is gone → `/v1/convert/file` (same multipart)
      and `/v1/convert/source` with `{"sources": [{"kind": "http", "url": ...}]}`. Updated the KFP pipeline + defaults,
      notebooks `5-rag/3-docling` and `5-rag/4-serving-embeddings`, chapter 5 step 6.
      - Measured on dkg2s (T4): syllabus ~4s, notebook 3 arXiv paper ~40s (19 tables). The pod is CPU-bound (~5.4 of 6
        cores), so the GPU node mainly gives Docling its own cores. CPU-only (`docling-serve-cpu:v1.43.0`, 4–8 cores)
        was ~6s / ~30s single-request: documented as fallback in the template.
      - **Concurrency settings are essential:** the default `DOCLING_SERVE_MAX_SYNC_WAIT=120` made 4 of 6 parallel
        conversions fail with HTTP 504 at 121s. Now `MAX_SYNC_WAIT=900`, `ENG_LOC_NUM_WORKERS=4`,
        `ENG_LOC_SHARE_MODELS=true`: 6 parallel papers all OK (~3 min wall), 10 parallel all OK (~5.5 min).
      - `strategy: Recreate` (one GPU): a rolling update left the new pod waiting for the GPU and the cluster autoscaler
        added two g4dn nodes on dkg2s (cordoned afterwards so they scale back to 0). Switching an *existing* Deployment
        to Recreate fails with SSA ("rollingUpdate may not be specified"); patch `spec.strategy` once, fresh installs are fine.
- [x] **Tekton pipelines fail when KFP fails** (2026-12-27): doc ingestion swallowed every error, evals never checked
- [x] **Doc-ingestion `commit-changes` fix** (2026-12-28): the retry loop ran `git rebase origin/main`, but the Tekton git-clone workspace has no remote-tracking refspec, so `git fetch origin main` only sets FETCH_HEAD. It now rebases onto `FETCH_HEAD`. Chart canopy-doc-ingestion-pipeline 0.0.10 (genaiops-helmcharts `dbb6512`).
      the run state; both now exit non-zero unless the run `SUCCEEDED` (doc ingestion timeout 600 → 1800s).
- [x] **S4 bucket changes sync on their own** (2026-12-27): bucket list mirrored into a tracked ConfigMap
      (`<release>-s4-buckets`), since Argo CD leaves hooks out of its diff (chart 1.0.1).
- [x] **Milvus chart README + icon** (chart 1.0.1).
- [x] **Gen AI Playground RAG hit `context_length_exceeded`** (2026-12-27): Llama 3.2 3B repeatedly calls `file_search`
      (even at temperature 0 it searched ~5 times before answering a question asked as a user message), and the
      Playground's dashboard-generated OGX config returns up to 4000 tokens per search (`max_tokens_in_context: 4000`),
      so the conversation passed `--max-model-len=20000`; OGX then truncates and retries (the flood of searches).
      Raised `llama-32` and `llama-32-fp8` to `--max-model-len=32768` (KV cache per replica: ~127k / ~152k tokens).
      Mitigation only: a longer loop can still overflow. Canopy's RAG is unaffected (one search per question).
- [ ] **llama-stack-image/**: no longer used (OGX default image). Remove once the
      migration is done.
- [ ] **simple-chat** source is not in this repo (image `quay.io/rhoai-genaiops/simple-chat:0.1`,
      a Llama Stack UI). Decide whether it moves to OGX or stays as is.
- [x] **MinIO replacement**: done, see "Replace MinIO with S4" in 4b.
- [x] **Models-as-a-Service**: RHCL/Kuadrant is now installed. Enable  _(done (ch11 on RHOAI MaaS))_
      `aigateway.modelsAsAService` + `dashboard.maasPortal` in the DSC when ready.
- [x] Removed the commented NFD/NVIDIA templates from `operators/` and `toolings/`
      (GPU reference manifests now live in `cluster-prep/gpu/`).
- [x] **From-scratch test** on a clean OCP 5.0.4 cluster (2026-12-19): `cluster-prep/remove-rhdp-keycloak.sh`
      → `cluster-prep/gpu/*` → `install.sh`. Fixed along the way: `install.sh` not executable,
      OTel operator not detecting cert-manager (fixed by restarting its pods after install), unbounded waits (now
      `WAIT_TIMEOUT`, default 30 min). All models, routes, simple-chat and the orientation app work
      end to end. The installplan-approver approved all 13 pinned operators.

## 4b. Planned course changes (after deploy-lab works as is)
Repos: `lab-instructions`, `genaiops-helmcharts`, `backend`, `frontend`, `mcp`, `genaiops-gitops`,
`evals`, `experiments`, `s4`.

- [x] **Remove Llama Stack** from the RAG and MCP chapters, and from canopy (backend/frontend),  _(done (chapters 5-12))_
      guardrails and evals. **Keep OGX enabled in deploy-lab** (DSC `ogx` component, `ogx.io` RBAC,
      the OGX image in the image puller): the RHOAI GenAI Playground needs it. Only canopy stops using
      it. `llama-stack-image/` can still be removed.
      - [x] **RAG chapter (5)** — branch `ocp5-rhoai36` in backend, experiments, genaiops-helmcharts,
        lab-instructions, deploy-lab. Embeddings come from a shared model served in `ai501`:
        `student-content/templates/embedding-model/` (LLMInferenceService `all-minilm-l6-v2`, modelcar
        `registry.redhat.io/rhai/modelcar-all-minilm-l6-v2:1.5`, vLLM CPU preset, `--runner=pooling`,
        same model as notebooks 1–3, 384 dims, max 256 tokens → clients send `truncate_prompt_tokens: -1`).
        Backend searches Milvus with `pymilvus` (`KnowledgeBase` in `app/main.py`, config keys
        `milvus_uri`, `vector_db_id`, optional `embedding_endpoint`/`embedding_model`); chat goes straight
        to vLLM. The KFP pipeline chunks/embeds/inserts itself and moves a real Milvus **alias**
        `latest` in test (params `milvus_uri`, `prod_milvus_uri`, `embedding_endpoint`). Notebook
        `4-using-ogx` → `4-serving-embeddings`. `nomic-embed-text-v1.5` was rejected: its config needs
        remote code from another HF repo at startup, which the offline vLLM image blocks.
      - [x] Rebuild the backend image: see "Image rebuilds" in section 4.  _(done (canopy-be 0.36))_
      - [x] Screenshots: `milvus-uri.png` (new, step 6 run parameters); remove `llama-stack-*.png`,  _(done)_
        `rag0.png`; check `big-picture-rag.jpg`.
      - [x] **Observability chapter (6)**: information-search config snippets updated; LlamaStack
        telemetry section, the "LlamaStack Token Metrics" dashboard step and other mentions removed
        (screenshot `metrics4.png` no longer used). Grafana backend panel renamed (chart 0.0.12).
      - [x] **Guardrails chapter (7)**: step 3 "Llama Stack integration" → "Canopy integration"
        (enable `shields` in the canopy-env backend). The backend's shielded chat now streams through
        NeMo's OpenAI-compatible `/v1/chat/completions` (`guardrails.config_id`), so NeMo runs input
        **and** output rails and calls the LLM itself (before: input-only `/v1/guardrail/checks`).
        Spikee target `llama_stack_nemo.py` → `nemo_guardrails.py`; `llama_stack_shields.py` removed.
        NeMo chart (0.0.4) fixed for RHOAI 3.6: LLM URL → HTTPS LLMInferenceService with the service CA
        via `caBundleConfig`; `hf_classifier` schema (`engine`/`model`/`base_url` instead of
        `backend`/`model_name`/`endpoint`); actions now return `RailOutcome`, so custom Colang flows use
        `$result.is_blocked`. Removed the unused custom image (`Containerfile`, `guardrail_checks_patch.py`):
        the RHOAI default NeMo image is used. Screenshots `llama-stack-*.png` no longer used.
      - [x] **Agents chapter (8)**: vLLM's `/v1/responses` was tested: text and function tools work, but
        it accepts and **ignores** `{"type": "mcp", "server_url": ...}` bindings for Llama 3.2 (server-side
        MCP is gpt-oss only), so it can't replace Llama Stack's MCP execution. Instead the student-assistant
        uses LangGraph + `langchain-mcp-adapters` (0.1.14): MCP tools are discovered client-side and become
        LangChain tools; the LLM is called via Chat Completions with vLLM tool calling. Backend agent is
        built lazily (backend starts even if the MCP server is down) and run with `ainvoke` (MCP tools are
        async). Notebooks 1–4 moved to the OpenAI client / Milvus + shared embeddings / MCP adapters
        (notebook 4 `%pip install`s the adapters until the workbench image is rebuilt; added to
        `custom-codeserver/requirements.txt`). Docs: OGX MCP upgrade steps removed, backend configs point
        to vLLM, `kfp.llsUrl` removed. Tested end to end (RAG → professor lookup → MCP `create_event`).
      - [x] **Introduce MCP Gateway in the agents chapter (8)**: route the agent's MCP traffic through a  _(done)_
        gateway (one entry point, tool federation, per-tool auth) instead of straight to the calendar server.
        - **Platform: already there.** RHCL 1.5 (installed for the LLMInferenceService AuthPolicy) ships MCP
          Gateway: `mcp-gateway-controller` runs in `kuadrant-system` (managed by the Kuadrant operator) and the
          `mcp.kuadrant.io` CRDs (`MCPGatewayExtension`, `MCPServerRegistration`, `MCPVirtualServer`) serve `v1`.
          No extra operator needed (RHCL 1.4 needed the separate Tech Preview `mcp-gateway` operator). RHOAI's
          `mcplifecycleoperator` (DSC: `Managed`) adds `MCPServer` (`mcp.x-k8s.io`) to run MCP servers from an image.
        - **Example:** `RedHatOne2027/agentops-in-action-workshop`, `automation/gitops/tenant-platform/templates/
          mcp-gateway.yaml` (per-user Gateway + `MCPGatewayExtension` broker + an `HTTPRoute` and an
          `MCPServerRegistration` per server, Keycloak realm with `tool:<name>` roles), `mcp-servers.yaml`
          (`MCPServer` CRs), `bootstrap-infra/templates/mcp-gateway-platform.yaml` (AdminNetworkPolicy so MCP
          servers are only reachable through the gateway), content modules 02/03/06/07.
        - **OpenShift gotchas they hit (written up in that template):** the Gateway needs the
          `networking.istio.io/service-type: ClusterIP` annotation (no LB → never Programmed); `parametersRef`
          ConfigMap for 1 Envoy replica + bounded resources (class default HPA 2–10 × 2 CPU) and a longer startup
          probe under AuthPolicy; `publicHost`/`privateHost` must be set (`<gw>-<gatewayclass>.<ns>.svc`); set
          `targetRef.namespace` explicitly (0.7.1 bug — recheck on 1.5); a NetworkPolicy letting
          `kuadrant-system` reach the broker on 8080 or registrations stay not Ready (and tenant deletion stalls).
          They reuse GatewayClass `data-science-gateway-class`.
        - **For us to check:** the calendar MCP server speaks SSE (`/sse`); the gateway federates over
          streamable HTTP (`/mcp`), so the server may need that transport. The gateway prefixes tool names
          (e.g. `calendar_create_event`), so the `student-assistant` prompt (which names tools) needs updating
          or an empty prefix. Client side is a small change: `MultiServerMCPClient` with
          `transport: streamable_http` to the gateway URL (+ token if auth is on). Decide whether per-tool auth
          (Keycloak) replaces or extends the `6-securing-mcp-servers` step (`mcp-server-auth`).
        - **Agreed design:**
          - *Course progression:* keep steps 1–3 direct (tools → MCP protocol → LangGraph agent with the
            calendar server). Introduce the gateway when taking agents to prod (step 4): many MCP servers,
            one endpoint, discovery/federation. Register a second server (the shared `mcp-weather` in `ai501`)
            so students see new tools appear without a code change. Step 6 (security) builds on it: keep a
            short "secure one server yourself" part (today's `mcp-server-auth` + Keycloak), then enforce
            per-tool roles once at the gateway with the existing Keycloak.
          - *One gateway per student and environment* (canopy, test, prod), not a shared one (a shared broker
            federates everyone's tools into one list: name collisions, everyone sees everyone's tools, shared
            policies). ~2 small pods each (Envoy at 50m/128Mi requests + broker).
          - *Delivery:* new chart `genaiops-helmcharts/charts/mcp-gateway` with the OpenShift settings baked in
            and a `servers:` list in values. Canopy env: install from the console Helm catalog; test/prod:
            `genaiops-gitops` `config.yaml` (registering a server = a GitOps commit).
          - *deploy-lab:* a `ReferenceGrant` in `ai501` so student gateways can route to `mcp-weather`.
          - *Backend:* `mcp_calendar_url` → e.g. `mcp_gateway_url` (streamable HTTP); update the
            student-assistant prompt and the evals' `expected_tools` for prefixed tool names.
        - **Feasibility check, done 2026-12-27 on `5w2jq` (scratch namespace, deleted afterwards). Result: works.**
          - Gateway + `MCPGatewayExtension` + `HTTPRoute`/`MCPServerRegistration` (`mcp.kuadrant.io/v1`) with the
            workshop settings (ClusterIP annotation, `parametersRef` 1 replica, `publicHost`/`privateHost` =
            `mcp-gateway-data-science-gateway-class.<ns>.svc.cluster.local[:8080]`, explicit `targetRef.namespace`,
            class `data-science-gateway-class`): Gateway Programmed and everything Ready in ~1 min, 2 pods.
          - Client: `MultiServerMCPClient({"gateway": {"url": "http://mcp-gateway-data-science-gateway-class.<ns>.svc.cluster.local:8080/mcp", "transport": "streamable_http"}})`
            discovered the 9 calendar tools as `calendar_*` (plus the gateway's own `discover_tools` and
            `select_tools`) and `calendar_get_upcoming_events` returned real events through the gateway.
          - **SSE servers do NOT work** behind the gateway ("failed to connect to upstream"). Both the current
            calendar MCP server (`/sse`) and `mcp-weather` in ai501 (Node, `GET /sse` + `POST /message`) are
            SSE-only. Registration `spec.path` sets the upstream path (`/mcp` for streamable HTTP).
          - **Protocol version:** the gateway opens upstream sessions with MCP `2025-11-25`; the calendar image
            (`calendar-mcp-server:v3`: fastmcp 2.13.1 / mcp 1.22.0, max `2025-06-18`) rejects it with HTTP 400,
            and `spec.supportedProtocolVersions` on the registration did not help. With fastmcp 2.14.7 /
            mcp 1.25.0 tool calls work.
          - **Needed changes in the `mcp` repo (calendar-mcp-server):** support `MCP_TRANSPORT=streamable-http`
            in `server.py` (one line: `mcp.run(transport="streamable-http", host=..., port=...)`), bump
            `requirements.txt` to `fastmcp>=2.14,<3` and `mcp>=1.25`, rebuild the image, update the Helm chart
            (env + service path). Keep SSE working for notebooks 2–3 or move them to streamable HTTP too.
          - **mcp-weather** (deploy-lab, `quay.io/rh-aiservices-bu/mcp-weather:0.1.0`) is SSE-only, so the
            federation demo needs a streamable-HTTP build of it (or another second server). The cross-namespace
            route itself worked: `ReferenceGrant` in ai501 (`from: HTTPRoute in <student ns>`, `to: Service mcp-weather`)
            made the registration Ready.
      - [x] **MCP Gateway implemented (2026-12-27), ready for a fresh-cluster test:**
        - `mcp` repo (`ocp5-rhoai36`): calendar MCP server supports `MCP_TRANSPORT=both` (Streamable HTTP `/mcp`
          + SSE `/sse` in one process; fastmcp 2.14.7 / mcp 1.30.0) → image `calendar-mcp-server:v4`, chart sets
          `both` and `v4`. New `mcp-weather-server/` (Python port of the weather server, same `getforecast` tool,
          both transports) → image `quay.io/rhoai-genaiops/mcp-weather:0.1`. Direct SSE clients (notebooks,
          tests, Playground) keep working unchanged.
        - `genaiops-helmcharts/charts/mcp-gateway` 0.0.1: Gateway (ClusterIP annotation, 1-replica
          `parametersRef`), `MCPGatewayExtension`, a broker NetworkPolicy, and an `HTTPRoute` +
          `MCPServerRegistration` per entry of `servers:`. **Prefixes are mandatory** (CRD pattern
          `^[a-z0-9][a-z0-9_]*$`), so tools become `calendar_*` / `weather_*`.
        - backend `canopy-be:0.33`: `student-assistant.mcp_url` (gateway, Streamable HTTP; transport inferred from
          the URL, `mcp_calendar_url` still works) and `bind_tools(..., parallel_tool_calls=False)` (Llama 3.2's
          template rejects >1 tool call per turn: "This model only supports single tool-calls at once!").
        - deploy-lab: weather server image swapped (port 8080, Playground entry still `/sse`); `ReferenceGrant`
          `mcp-gateway-to-mcp-weather` in ai501 for every `userN-canopy/-test/-prod`.
        - lab-instructions chapter 8 step 4: new step 5 adds `canopy/test/mcp-gateway/config.yaml` (calendar +
          weather), backend uses `mcp_url`, prompt uses prefixed tool names, extra weather question.
          Evals (step 5) only expect non-MCP tools, so they're unaffected.
        - Tested on 5w2jq (scratch namespaces): gateway Programmed, both registrations Ready (weather cross-namespace),
          agent through the gateway: `calendar_get_upcoming_events`, `calendar_create_event`, `weather_getforecast`.
        - [x] **Make `quay.io/rhoai-genaiops/mcp-weather` public** (new repo, created private by the push).  _(done (public))_
        - [x] Students can create Gateways / HTTPRoutes / ReferenceGrants / `mcp.kuadrant.io` objects in their own
          namespaces: ClusterRole `ai501-mcp-gateway-editor` + RoleBinding `mcp-gateway-editor` in
          `userN-canopy/-test/-prod` (`student-content/templates/datascienceproject/mcp-gateway-rbac.yaml`).
        - Brewet frontend stays in `quay.io/ckavili` for now (decision 2026-12-27).
        - [x] Instructions follow the chapter pattern: chapter 8 step 4 opens with *Many MCP Servers, One Endpoint*
          (why → install the `MCP Gateway` chart in `<USER_NAME>-canopy` from the console → last section of notebook 4
          points the agent at the gateway), then the GitOps version for test. Notebook 4 executed end to end against a
          real gateway (12 federated tools, weather + calendar calls).
        - **Console Helm catalogs are published from `main`** (chart-releaser): until `ocp5-rhoai36` is merged, the
          console shows neither `mcp-gateway` (new, 0.0.1) nor the gateway-ready calendar chart (`canopy-mcp-calendar`
          bumped to 1.0.5 so it republishes). GitOps steps work before the merge (Argo CD tracks the branch).
        - [ ] Step 6 (securing MCP servers): enforce per-tool auth at the gateway with Keycloak (design above).
        - Prod: no gateway needed as long as chapter 8 only enables `student-assistant` in test (the case today).
          If the agent is promoted to prod, add `canopy/prod/mcp-gateway/config.yaml` and `calendar-mcp` for prod.
      - [x] **Community plugins (Brewet) in deploy-lab** (2026-12-27): `toolings/templates/community-plugins/`
        (values `communityPlugins.brewet`): Brewet release as tested on 5w2jq (frontend
        `quay.io/ckavili/brewet:0.1.2-rhoai36`, rebuilt for the 3.6 proxy path), `community-plugins-config` in
        `redhat-ods-community-plugins`, NetworkPolicy `dashboard-allow-community-brewet`, and a post-install/upgrade
        hook Job that waits for `dashboard-operator`, restarts it and waits until `brewet` is in `federation-config`.
        Steps from `GenAIOps/rh-ai-community-plugins/ENABLE_BREWET_RHOAI_3.6.md`. Not yet run on a fresh cluster.
      - [ ] **(Cansu) Investigate agent harnesses**: how to introduce a harness in the course, and what the
        difference is between what Canopy does (a LangChain/LangGraph agent embedded in our backend: we write
        the loop config, tools and prompt) and a harness like OpenClaw or Hermes (a ready-made agent runtime).
        The agentops workshop (`RedHatOne2027/agentops-in-action-workshop`) runs Hermes, including sandboxed
        (OpenShell) and plain variants, which may be a useful reference.
      - [x] Chapter 8 naming: page `3-agentic-llamas.md` ("🦙 Agentic Llamas") → `3-agentic-frameworks.md`
        ("🕸️ Agentic Frameworks"), notebook `4-agentic-llamas.ipynb` → `4-langgraph-agents.ipynb`; unreferenced
        Llama Stack screenshots removed (`upgrade-lls.png`, `enable-mcp.png`, `helm-release-2.png`).
      - [x] **Big-picture diagrams need redrawing** (`<chapter>/images/big-picture-*.jpg`, one per chapter): the  _(done by Cansu, 2027-01-01)_
        chapter 8 one still shows Llama Stack in canopy/test/prod and MinIO; check chapters 3–12 for the same
        (Llama Stack → MCP Gateway / no orchestration layer, MinIO → S4, add the shared embedding model in ai501).
      - [x] **Chapters 9 and 10 without Llama Stack** (2026-12-27): Canopy calls TinyLlama
        (`http://tinyllama-predictor:8080/v1`, verified for a dashboard-deployed raw InferenceService with the custom
        CPU runtime) and FP8 (`https://llama-32-fp8-kserve-workload-svc.ai501.svc.cluster.local:8000/v1`, `llama32-fp8`)
        directly. **Gotcha found:** since chapter 7, guardrailed chat (the UI's `/summarization/chat`) goes backend →
        NeMo → NeMo's own main model, so switching the backend's summarization model alone has no effect while shields
        are on. NeMo chart 0.0.5 makes the models values (`llm` = main, `judge` = self_check_input); the NeMo operator
        restarts the pod on config change. NeMo also replaces its main model *name* with the request's `model`, so the
        backend's `shields.model` must match `llm.model`. Chapters 9/10 now update backend (summarization + shields.model)
        and the guardrails release; chapter 10's GitOps snippets also match chapters 5/8 (`milvus_uri`, `mcp_url`).
      - [x] **Later chapters still use Llama Stack** to add models: 11 (LiteMaaS), 12 (fine-tuned model) — they upgrade the `llama-stack-operator-instance` release and  _(done: ch11/12 use RHOAI MaaS; the llama-stack charts are still in genaiops-helmcharts (not removed on purpose))_
        point backend features at `llama-stack-service:8321`. Once they're migrated, remove the
        `llama-stack-operator-instance` / `llama-stack-playground` charts and the commented
        `grafana-dashboard-llamastack.yaml`.
      - [x] **AI501 syllabus still lists Llama Stack** (week 3 module, "Production AI Systems" track,  _(done 2026-12-30: ai501.html + PDF (rebuilt from `rdu-website/pdf-sources/`), rdu-website 0.0.3, RAG eval answers)_
        "AI/ML Platforms"). Source: `rdu-website/src/ai501.html` → `ai501-syllabus-15-ects.pdf`
        (no generator script; the PDF seems exported by hand). After updating and regenerating it,
        update the two matching `expected_result`s in lab-instructions
        `docs/5-grounded-ai/8-rag-evals.md` (the "technology stack" and "four tracks" questions),
        otherwise the RAG evals fail.
- [x] **Replace MinIO with S4** (branch `ocp5-rhoai36` in deploy-lab, genaiops-helmcharts,
      genaiops-gitops, lab-instructions, lab-runner, backend). The S4 chart lives in
      `genaiops-helmcharts/charts/s4` (copied from the `s4` repo, plus a `buckets:` list with a
      bucket-creation hook Job and `namespaceOverride`).
      - deploy-lab: the S4 manifests are **inlined** (rendered from that chart, no subchart/dependency):
        Loki storage → `toolings/templates/logging/s4.yaml` in `openshift-logging` (generated keys);
        guardrail models → `student-content/templates/guardrails/s4-detector-storage.yaml` in `ai501` + `upload-guardrail-detector-models`
        hook Job (HF download + S3 upload); per-user `s4-credentials` secrets replace `minio-secret`;
        bucket connections → `http://s4.<ns>.svc.cluster.local:7480`; values key `minio:` → `s4:`.
      - genaiops-helmcharts: `charts/minio` removed, DSPA → `s4:7480`.
      - genaiops-gitops: `toolings/minio` → `toolings/s4` (`chart_path: charts/s4`).
      - Tested 2026-12-19 as an in-place upgrade on the dev catalog cluster (`helm upgrade
        --reset-then-reuse-values`, which keeps the automation's attendees/password): LokiStack Ready on S4,
        guardrail detectors load their models from S4, 10/10 per-user `s4-credentials`, no `minio-secret` left.
        In an upgrade, the old Loki ingesters can't flush their buffered logs to the removed MinIO, so a
        few minutes of logs are lost and the last old ingester takes its full 10-minute grace period to
        terminate. Fresh installs aren't affected.
      - Routes: UI `s4-<ns>.<domain>`, S3 API `s4-api-<ns>.<domain>` (was `minio-ui-…` / `minio-api-…`).
      - Webhooks: S4 bucket notifications (Buckets → bucket → Notifications), no restart needed.
      - [x] Screenshots in lab-instructions: re-capture `4-ready-to-scale-201/images/minio-helm.png`,  _(done (S4 shots))_
            `minio-helm-2.png`, `dspa-minio.png` (S4 in the Helm catalog), `guidellm-results.png`
            (S4 Storage Browser), and add the new `5-grounded-ai/images/s4-webhook-1.png`,
            `s4-webhook-2.png`, `s4-upload-pdf.gif` (referenced, not created yet).
      - [ ] Merge genaiops-helmcharts to `main` so the chart is published (the toolings
            ApplicationSet, the OpenShift console Helm repo and lab-runner all read `main`).
- [x] **Replace LiteMaaS (chapter 11) with RHOAI MaaS** (2026-12-28, spiked on nd7zq).
      Platform (deploy-lab), self-contained in the charts so it works from install.sh AND from the
      RHDP automation (which repeats install.sh's helm steps instead of running it):
      `toolings/templates/maas/` (postgres with a generated password kept via lookup; `maas-default-gateway`
      on `data-science-gateway-class`, host `maas.<cluster_domain>` (looked up from the cluster Ingress
      config when not passed), default ingress cert, 500m/2Gi options; `redhat-ai-gateway-infra` as a
      pre-install hook only when missing; post-install/upgrade hook Job `maas-platform-setup`: Authorino
      TLS + RHCL 1.5 re-annotation, gateway `tls-resync` until the `maas-default-gateway-authn-ssl`
      EnvoyFilter exists, ai501 gateway-access label; warns instead of failing), DSC `aigateway` +
      `modelsAsAService` Managed (portal stays Removed, dashboard `modelAsService: true`);
      student-content publishes `llama-32` and `llama-32-fp8` (enable-auth + router gateway ref) with
      MaaSModelRefs `llama32`, `llama32-fp8` and one MaaSAuthPolicy `ai501-models-access`
      (system:authenticated). Participants: `maas-subscription` chart (genaiops-helmcharts) via their Argo CD
      (`toolings/maas-subscription/config.yaml`, USER_NAME prefix). Backend `canopy-be:0.36` (MODEL_API_KEY
      from `modelApiKey` Secret, public + service CA). ch11 rewritten (lab-instructions `0435856`).
      Spike findings: publishing does not restart the models and the internal workload URLs keep working
      without a key; MaaS route without key = 401; model IDs `publishers/ai501/models/<name>` (short name =
      404); unsubscribed model = 403; over budget = 429 (`rate_limit_exceeded`); no subscription = empty
      `/v1/models` and no key (`invalid_subscription`); the MaaS cert is public (ZeroSSL); students' Argo CD
      controller SAs are already cluster-admin (deploy-lab ClusterRoleBindings), so no extra RBAC.
      `redhat-ai-gateway-infra` must not be a Helm resource (the AI Gateway operator takes it over).
      Spike tooling with snapshot/health/rollback: `GenAIOps/maas-spike-nd7zq/` (local).
      - [x] Fresh-install test of the deploy-lab MaaS changes (pushed 2026-12-28).  _(done on nkb7n 2026-12-30 (plus captureUser, see 4c))_
      - [x] ch12 on RHOAI MaaS (2026-12-28, tested as user2 on nd7zq): save-model notebook pushes the modelcar
            through the internal registry service (`image-registry.openshift-image-registry.svc:5000`; the
            ~2 GB layer gets "connection reset by peer" on the external route); `maas-model` chart
            (genaiops-helmcharts) publishes it from `<user>-toolings` via the student's Argo CD:
            LLMInferenceService on the RHOAI CPU preset (`v3-6-0-kserve-config-llm-template-cpu`; override
            `VLLM_CPU_KVCACHE_SPACE=1`, the preset's 4 GiB doesn't fit in 8Gi), MaaSModelRef, its own
            MaaSAuthPolicy `<user>-socratic-model` (only the publisher; a platform policy listing every
            user's model goes Degraded "N model references are missing" until all students did ch12), and an
            image-puller RoleBinding in `<user>-canopy`. deploy-lab labels every `<user>-toolings` with
            `maas.opendatahub.io/gateway-access`. The student adds the model to the `<user>-canopy-test`
            subscription; the test backend's `socratic-tutor` calls
            `publishers/<user>-toolings/models/socratic-model` with the existing test key.
      - [x] Screenshots for ch12 (Argo CD socratic-model app).  _(done (Argo CD shots skipped on purpose))_
      - [x] `student-content/templates/litemaas/` removed (group + ClusterRole for oauthclients). Still to do:
            lab-runner m11 installs LiteMaaS; `11-maas/images/before-after-maas.svg` mentions LiteMaaS (diagram, user).
      - [x] Screenshots for ch11 (API keys and subscriptions page, Argo CD app).  _(done (Gen AI studio > API keys, My subscriptions, My Usage))_
      - [ ] Gateway guardrails (AIGuardrail -> NemoGuardrails) parked; see CAI-Field-Manual-MaaS guardrails.md.
      - **MaaS usage dashboards** (Observe & monitor; errors "Loki query_range 502" and "No datasource found
        for kind 'LokiDatasource' and name 'usage-logs-all'"): RHOAI creates the usage-logs tenancy proxy and
        dashboards with MaaS, but the Loki behind them needs DSCI `spec.monitoring.usageLogs` (3.6 deploys
        LokiStack `data-science-usage-logs-lokistack` + collector). Fixed 2026-12-28: S4 (openshift-logging)
        bucket `usage-logs`, Secret `usage-logs-s3` in redhat-ods-monitoring, DSCI usageLogs (1x.demo, gp3-csi)
        set by the `maas-platform-setup` job. Do NOT set MaaS Config `usageLogging: true`: it repoints the
        proxy at a LokiStack named `usage` (3.5-style manual setup) and breaks the DSCI one.
- [x] **InferenceService → LLMInferenceService** in the course content and charts (deploy-lab done).  _(done (ch9 keeps an InferenceService on purpose: the wizard's default))_
- [x] **Screenshots:** all OpenShift console and RHOAI dashboard screenshots in `lab-instructions`.  _(done 2026-12-29/30, except the ones the walkthrough retakes)_
- [x] **Slides** that cover Llama Stack.  _(done by Cansu, 2027-01-01)_
- [ ] **NeMo Guardrails visible in MLflow traces** (ch7; proposal, parked 2026-12-28). Autolog only sees the
      backend's own call to NeMo (it looks like a plain chat completion); the rails run in the NeMo pod, out of
      autolog's reach. NeMo 0.24 returns its own log when the request sets
      `"guardrails": {"config_id": ..., "options": {"log": {"activated_rails": true, "llm_calls": true}}}`
      (verified on nd7zq: each rail with type/name/started_at/finished_at/stop, LLM calls with task/duration/tokens,
      and `stats`). Plan: in `worker_with_guardrails` (backend `app/main.py`) wrap the call in a `nemo-guardrails`
      span (config_id, blocked/rail), then add child spans per activated rail and LLM call using
      `mlflow.start_span_no_context(..., start_time_ns=...)` / `span.end(end_time_ns=...)`. About 30 lines,
      backend only, new image `canopy-be:0.35` (check the tag is free). Alternatives rejected: autolog or NeMo
      OTel tracing inside the NeMo pod (custom image or MLflow credentials there, and a separate trace).
      Teaching angle: autolog for in-process calls, custom spans for services autolog can't see.
- [x] **Calendar MCP server in the dashboard's "MCP servers" page** (investigated 2026-12-28 on nd7zq).  _(done (ch8 deploys it from the MCP catalog))_
      deploy-lab now sets `mcpCatalog: true` and `mcpRegistry: true` in OdhDashboardConfig. The page is served
      by the `model-registry-ui` BFF (kubeflow/hub): **Deployed** (`/api/v1/mcp_deployments`) lists
      `MCPServer` CRs (`mcp.x-k8s.io/v1beta1`, MCP lifecycle operator, DSC component `mcplifecycleoperator`
      is Managed) in the selected project; **Catalog** (`/api/v1/mcp_catalog`) reads `mcp_catalogs` from the
      `mcp-catalog-sources` ConfigMap in `rhoai-model-registries` (empty today), with entries in the same YAML
      format as the built-in `/shared-data/*-mcp-servers-catalog.yaml` (artifacts oci uri, runtimeMetadata
      port/path/args, tools). Annotations `mcp.opendatahub.io/catalog-server`, `registry-server`,
      `registry-version` link a deployment back to its catalog or registry entry.
      Test: an `MCPServer` with the mcp-weather image in user1-canopy became Accepted/Available/Verified (the
      operator does its own MCP handshake on `config.path`) and created a Deployment, a Service
      (`<name>:<port>`) and a NetworkPolicy. **Gotcha:** the default NetworkPolicy only lets the operator in;
      do NOT use `spec.network.ingressFrom` for that: it REPLACES the operator's rule, locks the operator out
      and Verified goes False (`context deadline exceeded`; my first test missed it because the old Verified
      status stuck). Fixed 2026-12-28 (mcp `ed2e396`): the chart's additive NetworkPolicy
      `<fullname>-allow-mcp-servers` (pods with an `mcp-server` label) allows the same namespace plus
      `<user>-toolings` (`allowFromToolings`, derived from the release namespace; `allowFromNamespaces` for
      more). Needed because the evals pipeline's tool unit tests run in `<user>-toolings` and call the MCP
      server in `<user>-test` (they failed with ConnectTimeout).
      Plan for the canopy-mcp-calendar chart: replace the mcp-server Deployment+Service with an `MCPServer`
      named `<fullname>-mcp-server` (keeps Service name and port 8080, so `:8080/sse` and `/mcp` URLs don't
      change), `envFrom` the existing ConfigMap, `config.path: /mcp`, network access via the additive NetworkPolicy; maybe behind a
      value. Upgrade caveat: existing Helm-owned Deployment/Service with the same names (fresh installs fine).
      Optional: an "AI501 MCP Servers" catalog source (calendar + weather) so they also show under Catalog,
      and do the same for mcp-weather in deploy-lab.
      **In progress (2026-12-28):** chart 1.0.6 done (MCPServer + `mcpServersNetworkPolicy`, mcp `2d86a37`);
      AI501 MCP catalog Job `student-content/templates/model-catalog/ai501-mcp-catalog-source-job.yaml`
      (calendar entry, env prerequisites with `defaultValue`), applied on nd7zq and loaded by the catalog.
      Story: University IT publishes the MCP server in the catalog; Canopy team installs the calendar
      app with default values (MCP server off by default), deploys the MCP server from the catalog in canopy, and
      uses one Argo app with `enabled=true` in test/prod. BFF notes: catalog API needs
      `namespace=rhoai-model-registries`; the catalog→MCPServer conversion has no env (dialog handles
      prerequisites) and the default name is the catalog name (`edu.redwood/calendar-mcp-server`), so
      students set the name in the dialog. The dialog does NOT prefill the catalog's environmentVariables
      (only `config.port`/`path`), so students add `env` (CALENDAR_API_BASE_URL, MCP_TRANSPORT=both) in the
      YAML; without MCP_TRANSPORT the server runs stdio and fails the operator's handshake.
      **Done (2026-12-28):** renamed to `canopy-calendar-mcp-server` everywhere (backend default + values,
      tests, ch8 notebooks, lab-instructions ch8/11/12, mcp-gateway values, evals pipeline 0.0.14,
      llama-stack chart 1.1.56, lab-runner, calendar chart value `calendarMcpServer.name`), canopy-be 0.35,
      ch8 step 1 rewritten (calendar app with `enabled=false`, MCP server from the catalog), ch8 step 4
      adds calendar-mcp + mcp-gateway to test AND prod (backend change stays test-only). Student Argo CD
      can create MCPServer/Gateway/MCPServerRegistration/NetworkPolicy in test and prod.
      - [x] Screenshots for the catalog flow (catalog page, details, Deploy dialog, Deployed tab).  _(done)_
      - Chart default is now `calendarMcpServer.enabled: false` (canopy installs with defaults, no YAML
        step); GitOps configs and lab-runner set `enabled: true` + `name` explicitly.
      - [x] Console Helm catalog has calendar chart 1.0.5 until the merge: 1.0.5 has no  _(mitigated until the merge: console catalogs point at the ckavili fork on test clusters)_
            `mcpServersNetworkPolicy`, so a catalog-deployed server is unreachable from the backend and
            the workbench until 1.0.6 is published.
- [ ] **Weather MCP server: return dates in the forecast** (idea, not planned; 2026-12-28). ch8 now uses
      weather for outdoor scheduling (notebook `5-mcp-gateway.ipynb`, `student-assistant` prompt rule 3:
      forecast → book 15:00–17:00 on the best day). With Llama 3.2 3B it books an event in most runs, but the
      forecast only names days ("Wednesday"), so the model often gets the date wrong (next week, even 2024)
      and sometimes stops before booking; tested ~25 runs on nd7zq, accepted as a small-model limitation
      (the instructions say so). If needed: print `name (YYYY-MM-DD)` from the NWS period `startTime` in
      `mcp/mcp-weather-server/server.py`, release `mcp-weather:0.2` (new tag), bump deploy-lab. Don't put an
      example tool call in the prompt (the model prints it instead of calling) or force more steps (loops).
      Also: one NWS forecast call timed out (15 s) during testing; the prompt now says not to invent weather.
- [ ] **Library MCP server** (option for later): a student-centric server published by University IT
      (book availability, study rooms) instead of or next to weather in the gateway.
- [x] **Brewet intro after DSPA** (lab-instructions, where the DSPA is set up): short note along the lines of  _(done 2026-12-30: ch4 sets up Brewet to read the GuideLLM results; ch5 uploads with Brewet)_
      "we deployed S4 with Argo CD already and it has its own UI (here); OpenShift AI also comes with Community
      Plugins (more in an additional chapter), don't worry about it, let's set it up for now". Needs the
      additional Community Plugins chapter too.
- [x] **Big Picture: show the shared embedding model** (`all-minilm-l6-v2` in `ai501`) in the diagrams (user).  _(done, 2027-01-01)_
- [x] **Guardrails extra credit: red teaming with RHOAI.** Use an intro and an Arcade demo like the "Garak  _(done (ch7 `6-extra-credit-garak.md`))_
      Adversarial Test" section of the fed-aura-capital workshop:
      https://rh-aiservices-bu.github.io/fed-aura-capital-rhai-workshop/modules/05-security/02-guardrails.html#_exercise_9_garak_adversarial_test_results

## 4c. 2026-12-30 walkthrough on nkb7n (fresh cluster): open items

- [ ] **S4 0.6.0**: genaiops `s4` chart 1.0.3 uses `quay.io/rhoai-genaiops/s4:0.6.0-dev-83f880e` (mirror of upstream
      `dev`: native RGW notifications, one event per upload instead of two, notifications on buckets created later,
      auth-bypass fix). When 0.6.0 is released (upstream PR #200): back to `quay.io/rh-aiservices-bu/s4`, and recheck
      the ch5 page 9 notification screenshots.
- [ ] **Brewet** (waiting on a colleague): bucket notifications (then ch5 page 9 can drop the S4 UI), #222 uploads
      over 32 MiB, RHOAI 3.6 proxy path upstream (the frontend still runs from `quay.io/ckavili/brewet:0.1.2-rhoai36`).
- [ ] **Until the merge, per test cluster**: Gitea `main` <- GitHub `ocp5-rhoai36` for every user (fast-forward,
      appsets' `target_revision` default `ocp5-rhoai36`), console HelmChartRepositories -> `ckavili.github.io`,
      lab-runner env `LAB_RUNNER_CHARTS_REF=ocp5-rhoai36`.
- [x] Publish NeMo chart 0.0.7 (passthrough) and S4 chart 1.0.3 in the `ckavili` catalog (user).  _(both in the catalog, installed from it on bt8gf)_
- [x] ch10 `fp8-backend-upgrade2.png`: matches the real 3.6 upgrade page (checked 2026-12-31 on bt8gf), no retake needed.
- [ ] Clusters where lab-runner < 0.0.14 installed NeMo as `canopy-guardrails`: `helm uninstall canopy-guardrails`
      before rerunning lab-runner (it now uses the docs' name `nemo-guardrails-orchestrator`).
- Won't fix: the Canopy UI starts its metrics server on the first page view, so its scrape target is down after a
  restart until someone opens the UI (would need a new canopy-ui image).
- Done 2026-12-30:
  - lab-runner 0.0.10-0.0.14: evals webhook on `genaiops-gitops`; MLflow URL with `/mlflow`; image permissions
    (root-owned `.cache` from emulated builds broke helm); wait for the S4 documents bucket; NeMo release name.
  - NeMo chart 0.0.7 `passthrough: true` (TinyLlama answered empty through NeMo in ch9; tested ch7/ch9/ch11).
  - canopy-grafana 0.0.14: four Canopy UI panels queried metrics or labels the UI doesn't export.
  - MaaS telemetry (deploy-lab setup job): `logs.captureUser`, `metrics.captureUser/captureGroup`; My Usage and
    the admin Usage tab now show per-user data. ch11 page 4 shows students their own usage.
  - Brewet in ch4 (GuideLLM results) and ch5 (uploads; verified that a Brewet upload triggers the ingestion pipeline).
  - AI501 syllabus without Llama Stack (rdu-website 0.0.3).

## 4d. 2026-12-31 student walkthrough on bt8gf (fresh cluster, ch1-ch12 incl. extra credits, no lab-runner)

user1 followed the instructions literally (browser for UI steps, workbench terminal, notebooks headless). Garak skipped.
Everything works end to end; doc fixes are in lab-instructions `1de8a33`.

- [ ] **Student Assistant with Llama 3.2 3B** (ch8 p4): `I need help understanding quantum chromodynamics.` stopped
      after `search_knowledge_base` with "Let me try searching again." in 7 of 7 tries (with or without a stronger
      prompt line); the more explicit question reaches `find_professors_by_expertise` but may book on a wrong date
      (2024) or claim a booking it didn't make. The date in the prompt is correct ("Today is Thursday 2026-12-31").
      Docs now warn and suggest the explicit question. Options: bigger model for the agent, or a simpler workflow.
- [x] **canopy-backend chart has no readinessProbe**  _(done: backend chart 0.1.7 + canopy-be 0.37, readinessProbe on the new `/health` endpoint, preStop 10s, grace 45s, no liveness probe on purpose; tested on jzcv8 with a restart mid-run)_: after a config change the new pod gets traffic before uvicorn
      listens; an eval run that hits it fails with a connect error (seen once when several eval runs queued up).
- [ ] **Release dependencies** (links/charts that only work after merging to `main` and publishing upstream):
      token-visualizer 1.0.4 (ch3 Argo CD form uses `rhoai-genaiops.github.io`, which still has 1.0.3), ch6 link to
      `deploy-lab/.../cloud-model/llminferenceservice.yaml`, ch11 `charts/maas-subscription`, ch12 `charts/maas-model`.
- [ ] Students can't delete MLflow datasets (PERMISSION_DENIED); not needed by the course, noted only.
- [x] **Collection promotion PR** restored (helmcharts `4ac1d29`/`9d3869f` cherry-picked from PR #46 with David as
      author, then up to `459698b`, canopy-evals-pipeline 0.0.22): off by default (`collectionPromotion.enabled`),
      ch5 page 9 turns it on, so ch4 shows the plain pipeline. Tasks `fetch-gitops-repository` and
      `promote-collection-to-prod` (Task `promote-collection`, branch `promote-collection-<id>`), with
      `when: VECTOR_DB_ID notin [""]`. Student's own Gitea credentials, link to the eval runs, one PR per collection
      (no auto-close, by choice). lab-runner 0.0.15 (`e625a3f`). Tested on bt8gf: flag off/on, upload -> PR #5,
      push to `evals` -> both promotion tasks skipped. Docs `33f47f5`.
- [ ] Publish backend chart **0.1.7** in the `ckavili` catalog (user; ch3 console install uses the catalog, test/prod use the chart from Git).
- [ ] Helmcharts PR #46: Cansu talks to David (its commits are in `ocp5-rhoai36`).
- [x] **Eval pipeline runs took 7-15 min** (2027-01-01): not the model or the embeddings, but now and then the 3B LLM
      judge generating thousands of tokens until the 600 s client timeout. evals `dd18a26`: MLflow
      `rhoai-3.6` (was `rhoai-3.4-ea.1`), `inference_params={"max_tokens": 1024}` on the judges that accept it, and
      `MLFLOW_GATEWAY_ROUTE_TIMEOUT_SECONDS=60` for every judge call (RetrievalGroundedness can't be capped; in 3.17
      judges go through MLflow's gateway client, not LiteLLM). 5 concurrent runs on bt8gf: worst KFP task 876 s ->
      604 s, no stall beyond 60 s; RAG results show partial failures instead of coming back empty. Each run still
      spends ~80 s on `pip install` (MLflow built from git) and ~90 s of KFP overhead.
- [x] **2027-01-01 fresh cluster jzcv8** (pre-merge setup: Gitea -> `ocp5-rhoai36` for 5 users x 5 repos, appset
      defaults, console chart repos -> `ckavili`, lab-runner `LAB_RUNNER_CHARTS_REF`): platform healthy, lab-runner
      0.0.15 ch2-ch11 pass (ch12 needs the notebooks first, by design). Eval KFP tasks 4-6.5 min, no judge stalls;
      collection promotion: a new upload -> ingestion -> evals -> PR #1 "Promote collection ..."; ingestion-triggered
      runs show `promote-collection-to-prod`, the others skip it. MLflow 3.17 sent some calls to its default judge
      `openai:/gpt-4.1-mini` (tool extraction from traces) -> evals `2db206a` sets
      `MLFLOW_GENAI_JUDGE_DEFAULT_MODEL=openai:/llama32`, verified. lab-runner writes prod's collection itself
      ("📌 Prod reads collection"), so its own ingestion has nothing left to promote.
- [x] **canopy-backend restarts during an eval run** (readinessProbe item above)  _(fixed by backend chart 0.1.6/0.1.7: 11/11 calls 200, no failed scores)_: besides "Connection refused", the
      old pod is killed before its async MLflow traces are sent, so RAG/tool-call scores fail with "trace not
      found". Needs a readinessProbe and a graceful shutdown that flushes traces. Seen on jzcv8 whenever a config
      commit (ingestion, lab-runner) landed during a run.
- Won't fix (lab-runner is a teacher app, students don't use it): **lab-runner isn't safe for concurrent users**: `clients/mlflow.py` sets `MLFLOW_WORKSPACE` (and the token) in
      the process environment, so parallel runs write prompts into another user's workspace (seen with 4 users:
      all `summarization` prompts landed in user5-canopy). Run users one at a time.
- [ ] **Cluster capacity for 5 users**: on bt8gf (3 schedulable workers), once user1 had finished the whole course
      (3-CPU workbench from ch10/12, TinyLlama, Socratic model, NeMo x3, Milvus x3), new workbenches for other users
      stayed Pending: "Insufficient cpu" and "exceed max volume count". Check the worker count/size in agnosticv for
      5-user deliveries.
- bt8gf leftovers: user2-user5 only went through ch2 (their workbenches are stopped).
- Checked and fine: S4 1.0.3 (one event per upload, Test Endpoint sends one extra run as the docs say), NeMo 0.0.7,
  Grafana 0.0.15 (all panels have data), EvalHub (70%), GEPA notebook, Spikee (43.75% -> 6.25%), MCP catalog deploy,
  MCP Gateway, TinyLlama wizard, FP8, MaaS keys/429/My Usage/sealed secret, Socratic model through MaaS.

## 5. TODO: course helm charts (other repos)
| Repo / chart | Change needed | Status |
|---|---|---|
| genaiops-helmcharts | LlamaStackDistribution → `ogx.io/v1beta1` OGXServer (new schema: `providers`, `resources.models`, `storage`) | ☐ |
| genaiops-helmcharts / frontend / backend / mcp | Model URLs `http://llama-32-predictor.ai501.svc.cluster.local:8080` → `https://llama-32-kserve-workload-svc.ai501.svc.cluster.local:8000` (+ trust service CA) | ☐ |
| any chart deploying models | InferenceService + ServingRuntime → LLMInferenceService | ☐ |
| any chart using ModelRegistry | `oauthProxy` → `kubeRBACProxy` | ☐ |
| canopy charts (frontend/backend) | verify against OGX endpoints | ☐ |

## 6. Exercise walkthrough tracking
Fill this in while going through the course on the new cluster.

| Module / exercise | Works? | Screenshots to update | Instruction changes | Notes |
|---|---|---|---|---|
| | | | | |

Things to look at specifically:
- [x] GenAI Studio / playground with the new HTTPS `base_url` (`playground-config.yaml`)  _(checked in the 2026-12-29/30 walkthrough)_
- [x] OGX (former Llama Stack) exercises: API/client differences  _(checked in the 2026-12-29/30 walkthrough)_
- [x] NeMo Guardrails with the RHOAI default image (was a custom `hf_classifier_v13` build; the reason is unknown)  _(checked in the 2026-12-29/30 walkthrough)_
- [x] MLflow 3.17 UI and tracking API  _(checked in the 2026-12-29/30 walkthrough)_
- [x] Model registry / model catalog (AI Hub) UI and the custom catalog source job  _(checked in the 2026-12-29/30 walkthrough)_
- [x] Model serving UI: models are now LLMInferenceService (llm-d)  _(checked in the 2026-12-29/30 walkthrough)_
- [x] Pipelines (DSPA) and the custom workbench image  _(checked in the 2026-12-29/30 walkthrough)_
- [x] MCP calendar OAuth flow (Keycloak)  _(tested 2026-12-31 on bt8gf: 401 without token, token from Keycloak, 9 tools, event created)_
- [x] Dashboard screenshots in general (3.6 UI changes)  _(checked in the 2026-12-29/30 walkthrough)_

---

## 7. Release and rollout plan (how this reaches the RHDP catalog)

### How the RHDP catalog items consume this repo
| Catalog item (agnosticv `agd_v2/ai501-genaiops-aws`) | Automation version (`rhpds/ai501-genaiops-automation`) | deploy-lab it clones |
|---|---|---|
| prod / test | `v1.0.0` tag (pinned in `common.yaml`), frozen | **deploy-lab `main`** (bare `git clone`, default branch) |
| dev (`dev.yaml`, OCP 5) | automation `main` | `main` today; `ocp5-rhoai36` once the automation PR below is merged |

Consequences:
- ⚠️ **Do not merge `ocp5-rhoai36` into deploy-lab `main` until prod runs a newer automation
  release.** Prod (automation `v1.0.0`) always clones deploy-lab `main`. Any push to `main` goes
  straight into prod provisioning.
- The automation variable `ocp4_workload_ai501_deploy_lab_repo_version` is set to `main` in
  agnosticv `common.yaml`, which overrides role defaults, and the clone task never uses it. The
  automation therefore gets a **new** variable, `ocp4_workload_ai501_deploy_lab_ref`, that agnosticv doesn't set.
- Changes on automation `main` only reach dev. prod and test stay on the frozen `v1.0.0` tag.

### Steps
| # | Step | Repo | Who | Status |
|---|---|---|---|---|
| 1 | Push the `ocp5-rhoai36` branch | deploy-lab | us | ☑ |
| 2 | From-scratch test on a clean OCP 5 cluster: `cluster-prep/` → `install.sh` | deploy-lab | us | ☐ |
| 3 | Merge the automation PR (WIP draft): new `ocp4_workload_ai501_deploy_lab_ref` (default `ocp5-rhoai36`), `git clone -b`, role updated for RHOAI 3.6 | automation `main` | us | ☐ |
| 4 | Provision the **dev** catalog item and iterate (fixes go to deploy-lab `ocp5-rhoai36`, no release needed) | deploy-lab / automation | us | ☐ |
| 5 | Walk through the course exercises (section 6), update the course helm charts (section 5) | course repos | us | ☑ (bt8gf, 2026-12-31) |
| 6 | Cut a deploy-lab release tag (e.g. `v2.0.0`) from `ocp5-rhoai36` | deploy-lab | us | ☐ |
| 7 | Set the `ocp4_workload_ai501_deploy_lab_ref` default to that tag, cut automation release (e.g. `v2.0.0`) | automation | us | ☐ |
| 8 | agnosticv: bump the automation version in `common.yaml` to the new release **and** move the OCP 5 settings (`host_ocp4_installer_version: "5.0"`, OCP 5 installer URL, RHEL 10 bastion) from `dev.yaml` to `common.yaml`/`prod.yaml` | agnosticv | maintainers (no merge rights) | ☐ |
| 9 | After prod runs the new automation: merge `ocp5-rhoai36` into deploy-lab `main` | deploy-lab | us | ☐ |
| 10 | Optional cleanup: drop the unused `ocp4_workload_ai501_deploy_lab_repo_version` from agnosticv `common.yaml` | agnosticv | maintainers | ☐ |

Until step 8 is done, keep deploy-lab `main` working on **OCP 4.20 / RHOAI 3.4**. Prod hotfixes still go to `main`.
