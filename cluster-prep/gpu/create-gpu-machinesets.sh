#!/bin/bash
#
# Create GPU machinesets on an AWS OpenShift cluster with the taints the lab's
# model definitions expect (student-content LLMInferenceServices / docling):
#
#   g5   (A10G) x2  ->  taint nvidia.com/gpu=g5:NoSchedule    (llama-32, llama-32-fp8)
#   g4dn (T4)   x1  ->  taint nvidia.com/gpu=g4dn:NoSchedule  (docling)
#
# The first worker machineset is cloned (same AMI, subnet, security groups).
# Usage: ./create-gpu-machinesets.sh [source-machineset]
#   G5_REPLICAS / G4DN_REPLICAS / G5_TYPE / G4DN_TYPE can be overridden via env.
#
# NOTE: these are billed AWS instances. Not used by install.sh - the lab
# automation normally provides GPU nodes.

set -euo pipefail

NS=openshift-machine-api
SRC=${1:-$(oc get machineset -n "$NS" -o name | grep -- '-worker-' | head -1 | cut -d/ -f2)}
INFRA=$(oc get infrastructure cluster -o jsonpath='{.status.infrastructureName}')
AZ=$(oc get machineset "$SRC" -n "$NS" -o jsonpath='{.spec.template.spec.providerSpec.value.placement.availabilityZone}')

G5_TYPE=${G5_TYPE:-g5.2xlarge};     G5_REPLICAS=${G5_REPLICAS:-2}
G4DN_TYPE=${G4DN_TYPE:-g4dn.2xlarge}; G4DN_REPLICAS=${G4DN_REPLICAS:-1}

create() {
    local name=$1 type=$2 taint=$3 replicas=$4
    if oc get machineset "$name" -n "$NS" >/dev/null 2>&1; then
        echo "[INFO] $name exists, scaling to $replicas"
        oc scale machineset "$name" -n "$NS" --replicas="$replicas"
        return
    fi
    echo "[INFO] Creating $name ($replicas x $type, taint nvidia.com/gpu=$taint) from $SRC"
    oc get machineset "$SRC" -n "$NS" -o json | jq \
        --arg n "$name" --arg t "$type" --arg v "$taint" --argjson r "$replicas" '
        del(.metadata.uid, .metadata.resourceVersion, .metadata.creationTimestamp,
            .metadata.generation, .metadata.annotations, .metadata.managedFields, .status) |
        .metadata.name = $n | .spec.replicas = $r |
        .spec.selector.matchLabels["machine.openshift.io/cluster-api-machineset"] = $n |
        .spec.template.metadata.labels["machine.openshift.io/cluster-api-machineset"] = $n |
        .spec.template.spec.providerSpec.value.instanceType = $t |
        .spec.template.spec.metadata.labels["node-role.kubernetes.io/gpu"] = "" |
        .spec.template.spec.metadata.labels["cluster-api/accelerator"] = $v |
        .spec.template.spec.taints = [{"key": "nvidia.com/gpu", "value": $v, "effect": "NoSchedule"}]' \
    | oc create -f -
}

create "${INFRA}-gpu-g5-${AZ}"   "$G5_TYPE"   g5   "$G5_REPLICAS"
create "${INFRA}-gpu-g4dn-${AZ}" "$G4DN_TYPE" g4dn "$G4DN_REPLICAS"

echo "[INFO] Machines:"
oc get machines -n "$NS" -o custom-columns=NAME:.metadata.name,PHASE:.status.phase,TYPE:.spec.providerSpec.value.instanceType | grep gpu || true
