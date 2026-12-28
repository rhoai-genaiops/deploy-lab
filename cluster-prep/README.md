# cluster-prep

Things a lab cluster needs **before** `install.sh` runs. The lab automation normally
does this, so `install.sh` doesn't use anything here. Keep this folder as a reference and
for patching automation-provided setups.

## RHDP clusters with a pre-installed Keycloak
`remove-rhdp-keycloak.sh` switches the cluster login to the lab htpasswd provider
(`admin` / `openshift`, cluster-admin), checks that the login works, and then removes the
RHDP Keycloak, which clashes with the Keycloak from `student-content`.

## GPU (`gpu/`)
| File | Purpose |
|---|---|
| `create-gpu-machinesets.sh` | AWS: 2 × `g5.2xlarge` (taint `nvidia.com/gpu=g5`) + 1 × `g4dn.2xlarge` (taint `nvidia.com/gpu=g4dn`), cloned from a worker machineset |
| `01-operators.yaml` | NFD + NVIDIA GPU operator subscriptions |
| `02-nfd-instance.yaml` | NodeFeatureDiscovery instance |
| `03-clusterpolicy.yaml` | GPU ClusterPolicy (driver pinned to `620.70.10`) |
| `patch-driver-version.sh` | Pin the driver on an existing ClusterPolicy (e.g. one from the automation) |

Apply `01-operators.yaml` first, wait for both CSVs to succeed, then apply `02` and `03`.

> On OpenShift 5 / RHCOS 10 the GPU operator's default driver (595.91.07)
> crash-loops (`modprobe i2c_core`). Use 620.70.10 or newer.

## Order on a fresh cluster
1. `./cluster-prep/remove-rhdp-keycloak.sh` (only if the `keycloak` namespace exists)
2. `./cluster-prep/gpu/create-gpu-machinesets.sh`, then the GPU operator manifests
3. `./install.sh`
