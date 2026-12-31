# Known issues: OpenShift 5.0 / OpenShift AI 3.6

Product bugs and incompatibilities we hit while moving AI501 to OCP 5.0.4 / RHOAI 3.6.0
(December 2026), with the workaround used in deploy-lab. These are candidates for bug reports.
deploy-lab specifics are in [MIGRATION-OCP5-RHOAI36.md](MIGRATION-OCP5-RHOAI36.md).

| # | Product | Report to | Status |
|---|---|---|---|
| 1 | RHOAI dashboard: Infrastructure page | RHOAI | open (attempted workaround didn't hide the page) |
| 2 | RHOAI dashboard: GPU metrics with "All" projects | RHOAI | open (UX) |
| 3 | RHOAI monitoring: no GPU metrics with DCGM exporter 4.9 | RHOAI (+ NVIDIA FYI) | workaround |
| 4 | Red Hat build of OpenTelemetry: cert-manager not detected | OTel / RHOAI docs | workaround |
| 5 | KServe `llmisvc-controller-manager` caches missing AuthPolicy CRD | RHOAI | workaround |
| 6 | NVIDIA GPU operator 26.7 default driver crash-loops on RHCOS 10 | NVIDIA | workaround |
| 7 | `rhbk-operator` missing from the OCP 5 `redhat-operators` catalog | OCP / RHBK | workaround |

---

## 1. Dashboard Infrastructure page fails for non-admin users when Kueue/Ray/Trainer are Removed
- **Symptom:** as a regular user, *Observe & monitor → Infrastructure → Workloads* shows "Unable to load
  workloads" (own project) or "Some workloads could not be loaded" (projects with view access).
- **Cause:** the page lists `rayjobs.ray.io`, `trainjobs.trainer.kubeflow.org`, Kueue workloads etc.
  even when those DSC components are `Removed`. The CRDs don't exist, and for non-admin users the API
  answers 403 Forbidden (not 404). The dashboard logs "Unhandled error during Kube call: 403 … rayjobs.ray.io is forbidden".
- **Expected:** hide or skip workload types whose component is not Managed.
- **Workaround:** none yet. Setting `OdhDashboardConfig` `disableDistributedWorkloads: true` and
  `disableKueue: true` (`student-content/templates/odh-dashboard/patch-odhdashboard.yaml`) is applied
  but does **not** hide the page (checked 2026-12-19 after refresh and re-login). TODO: find the flag
  that controls the 3.6 Infrastructure page, or whether the dashboard needs a restart to pick it up.

## 2. Dashboard GPU utilization panel: "Bad Request" for non-admin users with Project = All
- **Symptom:** *Metrics → LLM Utilization → GPU utilization* shows "Bad Request. The request or
  configuration is malformed." when Project is "All".
- **Cause:** `data-science-thanos-querier-proxy` (kube-rbac-proxy) authorizes queries per namespace. A query
  without a `namespace` parameter produces no authorization attributes ("no attribute generated") and is rejected.
- **Expected:** for users without cluster-wide access, don't offer "All" (or query only accessible
  projects), and show a clear message instead of a raw error.
- **Workaround:** select a project. (On AI501 students also see no GPU data in their own projects, since
  the GPU models run in `ai501`.)

## 3. No GPU (DCGM) metrics in RHOAI monitoring with NVIDIA GPU operator 26.7 / DCGM exporter 4.9
- **Symptom:** GPU charts are empty for everyone. `DCGM_FI_DEV_GPU_UTIL` doesn't exist in the
  data-science Prometheus, while vLLM metrics work.
- **Cause:** DCGM exporter 4.9.0 (image `dcgm-exporter:4.7.0-4.9.0`, the GPU operator v26.7 default) exports metrics with unit suffixes:
  `DCGM_FI_DEV_GPU_UTIL_RATIO`, `DCGM_FI_DEV_GPU_TEMP_CELSIUS`, `DCGM_FI_DEV_FB_USED_BYTES`,
  `DCGM_FI_DEV_SM_CLOCK_HERTZ`, `DCGM_FI_DEV_MEMORY_CLOCK_HERTZ`, `DCGM_FI_DEV_BOARD_POWER_WATTS`,
  `DCGM_FI_PROF_GR_ENGINE_UTIL_RATIO`, … RHOAI 3.6's `data-science-collector` scrape job
  `dcgm-exporter-accelerator-metrics` keeps only the legacy names (`metric_relabel_configs` keep
  `DCGM_FI_DEV_GPU_UTIL|DCGM_FI_DEV_GPU_TEMP|…`), so every sample is dropped: the collector reports
  `scrape_samples_scraped=23`, `scrape_samples_post_metric_relabeling=0`. The `transform/gpu_metrics`
  processor (`/100` for `DCGM_FI_DEV_GPU_UTIL`) and the dashboard queries also use the legacy names; the
  new `_RATIO` metrics are already 0–1.
- **Verified:** discovery and network are fine. The target allocator assigns both DCGM exporters, and
  `up=1` for both.
- **Expected:** RHOAI accepts the new DCGM names (or both).
- **Workaround:** pin DCGM exporter **4.8.4** (`dcgm-exporter:4.6.1-4.8.4-distroless`), the last version with
  legacy names, via ClusterPolicy `dcgmExporter.repository/image/version`. Tested on OCP 5.0.4 with GPU operator
  26.7.3 and the DCGM 4.7.0 host engine: GPU utilization, temperature and memory reach the data-science Prometheus
  for all GPUs. Applied by the automation role (`ocp4_workload_ai501_dcgm_exporter_version`) and
  `cluster-prep/gpu/03-clusterpolicy.yaml`.

## 4. OpenTelemetry operator doesn't detect cert-manager on a freshly installed cluster, so RHOAI monitoring never becomes Ready
- **Symptom:** `Monitoring` CR `Ready=False`: "admission webhook vopentelemetrycollectorcreateupdatebeta.kb.io
  denied the request: mTLS is enabled with useCertManager but cert-manager is not available". Without the
  collector, no RHOAI metrics or traces. The AI501 automation failed at its collector wait in 3 of 4 runs.
- **Cause:** the operator (0.158.0, both builds tested) checks for cert-manager only when its pods start. On a
  fresh install that check fails ("Cert-Manager is not available to the operator"), most likely because its
  RBAC is still being created, and the result sticks until the pod restarts. A pod started later detects
  cert-manager fine. RHOAI's collector enables target-allocator mTLS, where `useCertManager` defaults to true.
- **Not a fix:** setting `CERT_MANAGER_AVAILABILITY=1` on the Subscription (the config dump still shows `0`).
  `oc rollout restart` doesn't help either: OLM reverts the deployment change, so the pods are not replaced.
- **Workaround (deploy-lab and automation):** after the operators are installed, delete the OTel operator pods
  (`app.kubernetes.io/name=opentelemetry-operator`) and check that every new pod logs
  "Cert-Manager is available to the operator" (`install.sh` `restart_otel_operator`, role tasks).

## 5. `llmisvc-controller-manager` caches "AuthPolicy CRD not available"
- **Symptom:** after installing Red Hat Connectivity Link *after* RHOAI, LLMInferenceServices stay
  `Ready=False` / `GatewayPreconditionNotMet`: "AuthPolicy CRD is not available, please install Red Hat Connectivity Link".
- **Workaround:** restart `deploy/llmisvc-controller-manager` in `redhat-ods-applications`. Fresh installs
  (RHCL before RHOAI's DSC) aren't affected.

## 6. NVIDIA GPU operator 26.7: default driver crash-loops on RHCOS 10
- **Symptom:** `nvidia-driver-ctr` CrashLoopBackOff after "modprobe: WARNING: Module i2c_core not found".
- **Cause:** i2c is built into the RHEL 10 kernel (`CONFIG_I2C=y`). The default driver container (595.91.07)
  treats the missing module as fatal.
- **Workaround:** ClusterPolicy `driver.version: 620.70.10` (handles it: "Module i2c_core is built into the kernel,
  skipping"). Applied by the automation role and `cluster-prep/gpu/`.

## 7. `rhbk-operator` is not in the OCP 5 `redhat-operators` catalog
- **Workaround:** install it from an RHDP OLM catalog snapshot (`operators/values.yaml` → `keycloak.catalogImage`).

## 8. EvalHub: participants can't start evaluations from the dashboard
- **Symptom:** Develop & train → Evaluations (or `POST /api/v1/evaluations/jobs`) as a project admin:
  `Forbidden (user=userN, verb=create, resource=evaluations)`.
- **Cause:** the operator binds its tenant role `evalhub-<instance>-user` in each tenant namespace only to
  `system:serviceaccounts:<ns>`, not to the namespace's users. The proxy checks `create
  evaluations.trustyai.opendatahub.io` in the `X-Tenant` namespace as the logged-in user.
- **Workaround:** RoleBinding per user to that Role (`student-content/templates/evalhub/user-rolebindings.yaml`).

## 9. EvalHub LM Evaluation Harness: in-cluster model endpoints and dataset issues
- **In-cluster HTTPS endpoints fail with HTTP 502:** the job's local proxy doesn't trust the OpenShift
  service CA (`x509: certificate signed by unknown authority` against `*-kserve-workload-svc:8000`).
  Workaround: use the model's public Route (`https://<route>/v1`), whose certificate is publicly trusted.
- **Completions only:** the adapter always uses lm-eval `local-completions` (`/v1/completions`); there is no
  `api_style`/chat backend in this build.
- **IFEval fails:** `Feature type 'Json' not found` (the job image's `datasets` library is older than the
  current IFEval dataset on Hugging Face).
- **Gated tokenizers:** the model name is used as the HF tokenizer id; Llama 3.2 is gated. Workaround:
  benchmark parameter `tokenizer` with a public copy (`unsloth/Llama-3.2-3B-Instruct`). The row-limit
  parameter is `num_examples`.

## 10. Observability metrics page takes 1-2 minutes to load
**Observe & monitor > Metrics** shows "Loading" until a 7 MB JavaScript chunk
(`4959.<hash>.js`) arrives through the dashboard route; on our clusters that took 60-110 seconds.
Students may think the page is broken. Workaround: tell them to wait.

## 11. Non-admin users see the admin dashboard tabs
With an empty `rhods-admins` group, regular users still see the admin dashboards in **Observe &
monitor > Metrics** (Cluster, LLM Traffic, LLM Utilization, LLM Performance, **Usage**). The admin
**Usage** tab reads the `usage-logs-all` datasource, which non-admins can't query, so it is just empty for them.
Both MaaS usage dashboards are created by the `maas-controller` and can't be hidden.

## 12. MaaS "My Usage" is empty until user capture is turned on
RHOAI leaves user capture off by default (GDPR), so the gateway's usage logs carry no `user_id`, and the
usage tenancy proxy filters every My Usage query on `user_id="<user>"`: the tab stays empty. The admin
Usage tab's "Active users" and "User" filter are empty for the same reason. Fix (deploy-lab's MaaS setup job
does it): `MaasTenantConfig default-tenant` `spec.telemetry: {enabled: true, logs: {captureUser: true},
metrics: {captureUser: true, captureGroup: true}}`. Only new requests carry the user.

## 13. MaaS "My Usage": two panels ignore the subscription filter
With a subscription selected, **Total tokens** and **Total rate limited** follow the filter, but **Total
requests** and **Success rate** keep showing every subscription. Not worked around; ch11 only shows the
"View by: By API key" chart.

## 14. MLflow: participants can't delete evaluation datasets
`delete_dataset` (and the UI delete) returns `PERMISSION_DENIED` for a project admin with
`MLFLOW_TRACKING_AUTH=kubernetes-namespaced`; reading and creating work. The course never deletes datasets.

## 15. Agent traces UI: export after "Create dataset" (to confirm)
Seen in the automated walkthrough (not confirmed by hand): after **Add to dataset** → **Create dataset**, the
new dataset existed but the trace wasn't exported, and reopening **Add to dataset** to tick it and **Export**
worked. Clicking **Create** a second time made a second dataset with the same name. Worth a manual check.

---

### Behaviour changes (not bugs, but they bit us)
- The RHOAI monitoring stack is only deployed when DSCI `monitoring.metrics/traces.storage` is set (the default DSCI has `metrics: {}`).
- LLMInferenceServiceConfig preset names are versioned (`v3-6-0-kserve-config-llm-template-cpu`); unversioned names don't resolve.
- With `rolloutStrategy maxUnavailable: 1` (single replica), an LLMInferenceService reports `Ready=True` while its pod is still initializing.
- Dashboard LLMInferenceServices get an HTTPRoute + Kuadrant AuthPolicy, so RHCL is effectively required.
