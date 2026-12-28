#!/bin/bash
#
# GenAIOps Lab Installation Script
# Deploys the AI501 lab environment on OpenShift
#

set -e

NAMESPACE="ai501"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

# Wildcard apps domain of the cluster (e.g. apps.ocp.xxxxx.sandbox123.opentlc.com)
CLUSTER_DOMAIN="${CLUSTER_DOMAIN:-$(oc get ingresses.config cluster -o jsonpath='{.spec.domain}')}"
if [ -z "${CLUSTER_DOMAIN}" ]; then
    echo "[ERROR] Could not detect the cluster wildcard domain. Are you logged in with 'oc'?"
    exit 1
fi

#------------------------------------------------------------------------------
# Helper Functions
#------------------------------------------------------------------------------

log_step() {
    echo ""
    echo "============================================================"
    echo "$1"
    echo "============================================================"
}

log_info() {
    echo "[INFO] $1"
}

# Default time limit (seconds) for each wait below. Generous on purpose:
# operator catalogs, operator pods and model images can take a while to pull.
WAIT_TIMEOUT=${WAIT_TIMEOUT:-1800}

# wait_until "<description>" <command...>
# Re-runs the command every 10s until it succeeds; fails after WAIT_TIMEOUT.
wait_until() {
    local desc=$1; shift
    local start=$SECONDS
    until "$@" >/dev/null 2>&1; do
        if (( SECONDS - start > WAIT_TIMEOUT )); then
            echo "[ERROR] Timed out after ${WAIT_TIMEOUT}s waiting for: ${desc}"
            return 1
        fi
        sleep 10
    done
}

# The OpenTelemetry operator checks for cert-manager only when its pods start,
# and on a freshly installed cluster that check fails ("Cert-Manager is not
# available to the operator") and sticks. RHOAI 3.6's data-science-collector
# uses target-allocator mTLS via cert-manager, so without this the OTel webhook
# rejects it and RHOAI monitoring never becomes Ready. Restart the operator pods
# once everything is installed and check that every pod detected cert-manager.
restart_otel_operator() {
    local ns=openshift-opentelemetry-operator sel=app.kubernetes.io/name=opentelemetry-operator
    for attempt in 1 2 3; do
        oc delete pod -n "$ns" -l "$sel" --wait=true
        wait_until "OpenTelemetry operator pods ready" \
            oc wait pod -n "$ns" -l "$sel" --for=condition=Ready --timeout=10s
        sleep 15
        local ok=true
        for p in $(oc get pods -n "$ns" -l "$sel" -o name); do
            oc logs -n "$ns" "$p" | grep -q "Cert-Manager is available" || ok=false
        done
        if $ok; then
            log_info "OpenTelemetry operator detected cert-manager"
            return 0
        fi
        log_info "OpenTelemetry operator did not detect cert-manager (attempt ${attempt}), restarting again"
        sleep 30
    done
    echo "[ERROR] The OpenTelemetry operator does not detect cert-manager; RHOAI monitoring will not work"
    return 1
}

# Wait until every Subscription in the given namespaces has an installed CSV
# in phase Succeeded. (A plain "oc wait csv --all" fails right away when the
# CSVs have not been created yet.)
wait_for_operators() {
    local timeout=${OPERATOR_TIMEOUT:-$WAIT_TIMEOUT}
    local start=$SECONDS
    for ns in "$@"; do
        for sub in $(oc get subscriptions.operators.coreos.com -n "$ns" -o name); do
            local csv=""
            until [ -n "$csv" ] && [ "$(oc get csv "$csv" -n "$ns" -o jsonpath='{.status.phase}' 2>/dev/null)" = "Succeeded" ]; do
                if (( SECONDS - start > timeout )); then
                    echo "[ERROR] Timed out waiting for ${sub} in ${ns}"
                    return 1
                fi
                sleep 10
                csv=$(oc get "$sub" -n "$ns" -o jsonpath='{.status.installedCSV}')
            done
            log_info "${ns}/${csv} Succeeded"
        done
    done
}

#------------------------------------------------------------------------------
# Step 1: Install Operators
#------------------------------------------------------------------------------

log_step "Step 1/5: Installing operators"

# ArgoCD gets cluster-scoped permissions in every userN-toolings namespace
attendees=$(grep attendees "${SCRIPT_DIR}/student-content/values.yaml" | cut -d':' -f2 | tr -d ' ')
ARGOCD_NS=$(for ((i=1; i<=attendees; i++)); do printf 'user%s-toolings\n' "$i"; done | paste -sd, -)
log_info "ArgoCD cluster-config namespaces: ${ARGOCD_NS}"

# Subscriptions use Manual approval; the chart's installplan-approver hook job
# approves only the pinned versions (operators/values.yaml -> pinnedOperators)
# and helm waits for it, hence the longer timeout.
helm upgrade --install ai501-base operators \
    --namespace "${NAMESPACE}" \
    --create-namespace \
    --timeout 25m \
    --set-string argocdClusterConfigNamespaces="${ARGOCD_NS//,/\\,}"

log_info "Wait for all operators to reach Succeeded"
wait_for_operators openshift-operators redhat-ods-operator openshift-operators-redhat \
    openshift-logging openshift-gitops-operator openshift-opentelemetry-operator \
    openshift-tempo-operator keycloak gitea-operator kuadrant-system

log_info "Restarting the OpenTelemetry operator so it detects cert-manager"
restart_otel_operator

log_info "Enabling OpenShift Pipelines and GitOps console plugins"
for plugin in pipelines-console-plugin gitops-plugin; do
    wait_until "ConsolePlugin ${plugin}" oc get consoleplugin "$plugin"
    if ! oc get consoles.operator.openshift.io cluster -o jsonpath='{.spec.plugins}' | grep -q "\"${plugin}\""; then
        oc patch consoles.operator.openshift.io cluster --type=json \
            -p "[{\"op\":\"add\",\"path\":\"/spec/plugins/-\",\"value\":\"${plugin}\"}]"
    fi
done

#------------------------------------------------------------------------------
# Step 2: Install Shared Toolings
#------------------------------------------------------------------------------

log_step "Step 2/5: Installing shared toolings"
helm dep up toolings
# Models-as-a-Service: maas-api runs in redhat-ai-gateway-infra and reads its DB secret there.
# Pre-create the namespace (the AI Gateway operator adopts it), so the chart can put the secret in it.
oc create namespace redhat-ai-gateway-infra --dry-run=client -o yaml | oc apply -f -
# Helm waits for the S4 bucket hook job (Loki storage), hence the timeout.
helm upgrade --install ai501-toolings toolings \
    --namespace "${NAMESPACE}" \
    --create-namespace \
    --timeout 15m \
    --set cluster_domain="${CLUSTER_DOMAIN}"

log_info "Configuring RHOAI monitoring (metrics + traces) on the DSCInitialization"
# RHOAI 3.6 only deploys the data-science monitoring stack (Prometheus, OTel
# collector, Tempo) when metrics/traces storage is configured. The DSCI is
# created by the operator itself, so we patch it instead of templating it.
wait_until "DSCInitialization default-dsci" oc get dscinitialization default-dsci
oc patch dscinitialization default-dsci --type merge -p '{
    "spec": {"monitoring": {
        "managementState": "Managed",
        "namespace": "redhat-ods-monitoring",
        "alerting": {},
        "metrics": {"replicas": 1, "storage": {"retention": "90d", "size": "5Gi"}},
        "traces": {"sampleRatio": "1.0", "storage": {"backend": "pv", "retention": "2160h0m0s", "size": "10Gi"}}
    }}
}'

log_info "Wait for DataScienceCluster to become Ready"
wait_until "DataScienceCluster default-dsc" oc get datasciencecluster default-dsc
oc wait datasciencecluster/default-dsc --for=condition=Ready --timeout="${WAIT_TIMEOUT}s"

log_info "Models-as-a-Service: Authorino TLS between the MaaS gateway and Authorino"
# The Kuadrant operator creates the Authorino instance, so it is configured here, not in the chart.
# On RHCL 1.5 the Authorino operator drops the serving-cert annotation when it adopts the Service,
# so annotate it after Authorino exists (RHOAIENG-103136).
wait_until "Authorino instance" oc get authorino authorino -n kuadrant-system
oc annotate svc authorino-authorino-authorization -n kuadrant-system \
    service.beta.openshift.io/serving-cert-secret-name=authorino-server-cert --overwrite
wait_until "Authorino serving certificate" oc get secret authorino-server-cert -n kuadrant-system
oc patch authorino authorino -n kuadrant-system --type=merge \
    -p '{"spec":{"listener":{"tls":{"enabled":true,"certSecretRef":{"name":"authorino-server-cert"}}}}}'
oc -n kuadrant-system set env deployment/authorino \
    SSL_CERT_FILE=/etc/ssl/certs/openshift-service-ca/service-ca-bundle.crt \
    REQUESTS_CA_BUNDLE=/etc/ssl/certs/openshift-service-ca/service-ca-bundle.crt
oc rollout status deployment/authorino -n kuadrant-system --timeout="${WAIT_TIMEOUT}s"
# The gateway may have been reconciled before TLS was on; touch it so odh-model-controller creates
# the TLS EnvoyFilter to Authorino (without it every MaaS call returns 500).
oc annotate gateway maas-default-gateway -n openshift-ingress maas.opendatahub.io/tls-resync="$(date +%s)" --overwrite
wait_until "MaaS gateway TLS EnvoyFilter" oc get envoyfilter maas-default-gateway-authn-ssl -n openshift-ingress
wait_until "maas-api healthy" sh -c "curl -sk -m 10 https://maas.${CLUSTER_DOMAIN}/maas-api/health | grep -q healthy"
# The shared models in ai501 are published through the MaaS gateway (student-content)
oc label namespace "${NAMESPACE}" maas.opendatahub.io/gateway-access=true --overwrite

log_info "Giving the data-science OTel collector more memory (default 256Mi is too low with many students)"
wait_until "OpenTelemetryCollector data-science-collector (RHOAI monitoring)" \
    oc get opentelemetrycollectors.opentelemetry.io data-science-collector -n redhat-ods-monitoring
oc patch opentelemetrycollectors.opentelemetry.io data-science-collector -n redhat-ods-monitoring \
    --type=json -p='[{"op": "replace", "path": "/spec/resources/limits/memory", "value": "1Gi"}]'


#------------------------------------------------------------------------------
# Step 3: Install Student Content
#------------------------------------------------------------------------------

log_step "Step 3/5: Installing student content"
log_info "Using cluster domain: ${CLUSTER_DOMAIN}"
# Helm waits for the hook jobs that create the S4 bucket and upload the
# guardrail detector models from Hugging Face, hence the timeout.
helm upgrade --install ai501-student-content student-content \
    --namespace "${NAMESPACE}" \
    --create-namespace \
    --timeout 30m \
    --set cluster_domain="${CLUSTER_DOMAIN}"

#------------------------------------------------------------------------------
# Step 4: Configure Authentication
#------------------------------------------------------------------------------

log_step "Step 4/5: Configuring OAuth with HTPasswd"
oc patch --type=merge OAuth/cluster -p '{
    "spec": {
        "identityProviders": [{
            "name": "Students",
            "type": "HTPasswd",
            "mappingMethod": "claim",
            "htpasswd": {
                "fileData": {
                    "name": "htpasswd-ai501"
                }
            }
        }]
    }
}'

#------------------------------------------------------------------------------
# Step 5: Configure Tekton
#------------------------------------------------------------------------------

log_step "Step 5/5: Configuring Tekton"

log_info "Disabling Tekton affinity assistant for cost optimization..."
oc patch tektonconfig config --type merge -p '{"spec":{"pipeline":{"disable-affinity-assistant":true}}}'
oc patch configmap feature-flags -n openshift-pipelines --type merge \
    -p '{"data":{"disable-affinity-assistant":"true","coschedule":"disabled"}}'
oc patch configmap config-defaults -n openshift-pipelines --type merge \
    -p '{"data":{"default-affinity-assistant-pod-template":"","default-pod-template":""}}'

log_info "Restarting Tekton controller to apply changes..."
oc delete pod -l app=tekton-pipelines-controller -n openshift-pipelines

#------------------------------------------------------------------------------
# Complete
#------------------------------------------------------------------------------

log_step "Installation Complete"
echo ""
echo "Next steps:"
echo "  1. Verify operators: oc get csv -n openshift-operators"
echo "  2. Check pods:       oc get pods -n ${NAMESPACE}"
echo "  3. List namespaces:  oc get namespaces | grep user"
echo ""
