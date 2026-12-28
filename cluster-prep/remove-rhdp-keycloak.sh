#!/bin/bash
#
# Prepare an RHDP OpenShift 5 cluster that comes with a pre-installed Red Hat
# build of Keycloak (namespace "keycloak", used as the cluster's OpenID login).
# That instance clashes with the Keycloak deployed by student-content, so:
#
#   1. switch cluster login to the lab htpasswd provider (user "admin" gets cluster-admin)
#   2. verify the htpasswd admin login works
#   3. remove the RHDP Keycloak (instance, operator, catalog, namespace, CRDs)
#      and the old OpenID identities
#
# Run it while logged in as the RHDP admin. Your current session keeps working
# (the htpasswd "admin" identity is mapped onto the existing "admin" user).
# Not used by install.sh.

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
TOOLINGS="${SCRIPT_DIR}/../toolings/templates/oauth"
ADMIN_PASSWORD=${ADMIN_PASSWORD:-openshift}
SERVER=$(oc whoami --show-server)

log() { echo "[INFO] $1"; }

if ! oc get namespace keycloak >/dev/null 2>&1; then
    log "No keycloak namespace found - nothing to clean up."
    exit 0
fi

log "1/3 Applying lab htpasswd secret and admin cluster-admin binding"
oc create namespace ai501 --dry-run=client -o yaml | oc apply -f -
oc apply -f "${TOOLINGS}/htpass-secret.yaml" -f "${TOOLINGS}/admin-cluster-admin.yaml"
# let the ai501-toolings helm release adopt them later
for r in "secret/htpasswd-ai501 -n openshift-config" "clusterrolebinding/ai501-admin-cluster-admin"; do
    # shellcheck disable=SC2086
    oc label $r app.kubernetes.io/managed-by=Helm --overwrite >/dev/null
    # shellcheck disable=SC2086
    oc annotate $r meta.helm.sh/release-name=ai501-toolings meta.helm.sh/release-namespace=ai501 --overwrite >/dev/null
done

# "add" maps the htpasswd admin onto the already existing (Keycloak) admin user;
# with "claim" the login would fail because that user already has an identity.
# install.sh switches it back to "claim" later.
oc patch --type=merge OAuth/cluster -p '{"spec":{"identityProviders":[{"name":"Students","type":"HTPasswd","mappingMethod":"add","htpasswd":{"fileData":{"name":"htpasswd-ai501"}}}]}}'

log "Waiting for the OAuth server rollout"
sleep 30
oc wait co/authentication --for=condition=Progressing=False --timeout=600s

log "2/3 Verifying htpasswd admin login (separate kubeconfig)"
TMPKC=$(mktemp)
trap 'rm -f "$TMPKC"' EXIT
for i in $(seq 1 12); do
    if KUBECONFIG="$TMPKC" oc login -u admin -p "$ADMIN_PASSWORD" --server="$SERVER" --insecure-skip-tls-verify >/dev/null 2>&1; then
        break
    fi
    sleep 15
done
if [ "$(KUBECONFIG="$TMPKC" oc auth can-i '*' '*' --all-namespaces 2>/dev/null)" != "yes" ]; then
    echo "[ERROR] htpasswd admin login / cluster-admin check failed - NOT removing Keycloak"
    exit 1
fi
log "admin / ${ADMIN_PASSWORD} works and is cluster-admin"

log "3/3 Removing RHDP Keycloak"
for id in $(oc get identities -o jsonpath='{range .items[?(@.providerName=="rhbk")]}{.metadata.name}{"\n"}{end}'); do
    oc delete identity "$id"
done
oc get secret -n openshift-config -o name | grep openid-client-secret | xargs -r oc delete -n openshift-config

oc delete keycloakrealmimport --all -n keycloak --timeout=120s || true
oc delete keycloak --all -n keycloak --timeout=180s || true
for sub in $(oc get subscriptions.operators.coreos.com -n keycloak -o name); do
    csv=$(oc get "$sub" -n keycloak -o jsonpath='{.status.installedCSV}')
    oc delete "$sub" -n keycloak
    [ -n "$csv" ] && oc delete csv "$csv" -n keycloak --ignore-not-found
done
oc delete catalogsource --all -n keycloak --ignore-not-found
oc delete namespace keycloak --timeout=300s
oc get crd -o name | grep 'keycloak.org' | xargs -r oc delete

log "Done. Log in with: oc login -u admin -p ${ADMIN_PASSWORD} ${SERVER}"
