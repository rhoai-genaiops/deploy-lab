#!/bin/bash
#
# Pin the NVIDIA driver version on an existing ClusterPolicy (e.g. one created
# by the lab automation).
#
# Why: on OpenShift 5 / RHCOS 10 the GPU operator (v26.7) default driver
# 595.91.07 crash-loops in nvidia-driver-ctr ("modprobe: Module i2c_core not
# found" - i2c is built into the RHEL 10 kernel). 620.70.10 handles it.
#
# Usage: ./patch-driver-version.sh [version]

set -euo pipefail

VERSION=${1:-620.70.10}
CP=$(oc get clusterpolicy -o jsonpath='{.items[0].metadata.name}')

oc patch clusterpolicy "$CP" --type merge \
    -p "{\"spec\":{\"driver\":{\"repository\":\"nvcr.io/nvidia\",\"image\":\"driver\",\"version\":\"${VERSION}\"}}}"

# The driver daemonset uses the OnDelete update strategy: recreate its pods
oc delete pod -n nvidia-gpu-operator -l app.kubernetes.io/component=nvidia-driver --wait=false 2>/dev/null \
    || oc get pods -n nvidia-gpu-operator -o name | grep nvidia-driver-daemonset | xargs -r oc delete -n nvidia-gpu-operator --wait=false

echo "[INFO] Driver pinned to ${VERSION}. Watch: oc get pods -n nvidia-gpu-operator -w"
