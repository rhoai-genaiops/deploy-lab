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
- Helm 4 uses server-side apply. Don't `oc patch` fields that a chart owns.
- Keycloak CRs use `k8s.keycloak.org/v2alpha1`. RHBK 26.6 warns "Please migrate to
  v2beta1".
- The DSC shows `False` for components set to `Removed` and for optional KServe
  add-ons (confidential containers, wide-EP / LeaderWorkerSet). This is expected.

---

## 4. TODO: side tasks
- [ ] **custom-codeserver**: rebuild on the new code-server base image, re-check
      `requirements.txt` / `frozen-requirements.txt` (kfp versions vs RHOAI 3.6
      pipelines), and bump the tag in `toolings/templates/custom-workbench/imagestream.yaml`.
- [ ] **llama-stack-image/**: no longer used (OGX default image). Remove once the
      migration is done.
- [ ] **simple-chat** source is not in this repo (image `quay.io/rhoai-genaiops/simple-chat:0.1`,
      a Llama Stack UI). Decide whether it moves to OGX or stays as is.
- [ ] **MinIO replacement** (planned after the migration).
- [ ] **Models-as-a-Service**: RHCL/Kuadrant is now installed. Enable
      `aigateway.modelsAsAService` + `dashboard.maasPortal` in the DSC when ready.
- [x] Removed the commented NFD/NVIDIA templates from `operators/` and `toolings/`
      (GPU reference manifests now live in `cluster-prep/gpu/`).
- [ ] **From-scratch test** on a clean OCP 5 cluster: `cluster-prep/` → `install.sh`.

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
- [ ] GenAI Studio / playground with the new HTTPS `base_url` (`playground-config.yaml`)
- [ ] OGX (former Llama Stack) exercises: API/client differences
- [ ] NeMo Guardrails with the RHOAI default image (was a custom `hf_classifier_v13` build; the reason is unknown)
- [ ] MLflow 3.17 UI and tracking API
- [ ] Model registry / model catalog (AI Hub) UI and the custom catalog source job
- [ ] Model serving UI: models are now LLMInferenceService (llm-d)
- [ ] Pipelines (DSPA) and the custom workbench image
- [ ] MCP calendar OAuth flow (Keycloak)
- [ ] Dashboard screenshots in general (3.6 UI changes)
