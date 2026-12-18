# KubeOps — Kubernetes Deployment & Monitoring Lab

A hands-on Kubernetes and DevOps learning project built around a lightweight online shopping application. The application is the workload; the primary goal is to implement, understand, document, and verify Kubernetes concepts in a real cluster.

> **Status:** Project initialized. Cluster provisioning and implementation are not yet complete.

## Project goals

- Containerize a small frontend, API backend, and PostgreSQL database.
- Deploy and operate the workload on a single-node K3s cluster on AWS EC2.
- Practise Kubernetes workloads, networking, configuration, storage, scaling, health checks, and security.
- Package deployments with Helm.
- Add Prometheus and Grafana monitoring.
- Build a GitHub Actions CI/CD workflow that builds and deploys application images.
- Document commands, architecture, troubleshooting, screenshots, and verified results.

## Planned architecture

```text
Developer
   |
   | git push
   v
GitHub repository ----> GitHub Actions ----> Container image registry
                                               |
                                               v
Internet --> K3s Ingress --> Frontend Service --> Frontend Pod
                   |                 |
                   |                 v
                   +----------> Backend Service --> API Pod
                                                   |
                                                   v
                                          PostgreSQL Service
                                                   |
                                                   v
                                         PostgreSQL StatefulSet
                                                   |
                                                   v
                                               PVC / PV

K3s metrics + application metrics --> Prometheus --> Grafana
```

This is the target design. Components will be marked complete only after they are deployed and tested.

## Repository layout

| Path | Purpose |
|---|---|
| `shopping-app/` | Minimal frontend, FastAPI backend, and database setup |
| `kubernetes/` | Kubernetes manifests and practical exercises |
| `helm/` | Helm chart for the application |
| `monitoring/` | Prometheus and Grafana configuration |
| `cicd/` | GitHub Actions workflows |
| `docs/` | Architecture, setup notes, commands, and learning notes |
| `screenshots/` | Evidence from verified implementation |

## Kubernetes topics

- Cluster fundamentals, nodes, namespaces, Pods
- Deployments, ReplicaSets, scaling, and self-healing
- Services, cluster DNS, Ingress
- ConfigMaps and Secrets
- PersistentVolumes, PersistentVolumeClaims, StorageClasses
- StatefulSets, DaemonSets, Jobs, and CronJobs
- Resource requests/limits, probes, Metrics Server, HPA
- RBAC, ServiceAccounts, and NetworkPolicies
- Helm
- Prometheus and Grafana
- GitHub Actions, image publishing, and deployment automation

## Planned environment

- Cloud: AWS EC2, Mumbai region (`ap-south-1`)
- OS: Ubuntu Server 24.04 LTS
- Kubernetes distribution: K3s (single-node lab cluster)
- Container runtime: containerd via K3s
- Database: PostgreSQL deployed inside Kubernetes
- Ingress: K3s bundled Traefik (planned)

Cloud resources will be created only after checking the current cost and security settings. No AWS resources are created by this repository initialization.

## Getting started

Implementation instructions will be added alongside each verified milestone. Do not apply manifests to a production cluster; this repository is intended for a learning lab.

## Progress

- [x] Create public GitHub repository
- [x] Initialize project README
- [ ] Add project plan and architecture documentation
- [ ] Create AWS EC2 lab host
- [ ] Install and verify K3s
- [ ] Deploy sample application
- [ ] Complete Kubernetes exercises
- [ ] Add Helm packaging
- [ ] Add Prometheus and Grafana
- [ ] Add GitHub Actions CI/CD
- [ ] Capture implementation evidence and publish project summary

## Security

- Never commit credentials, kubeconfig files, private keys, tokens, or populated `.env` files.
- Use Kubernetes Secrets for lab exercises and GitHub Actions Secrets for CI/CD credentials.
- Restrict SSH to your own IP and do not expose the Kubernetes API publicly.
- Review AWS billing and resource usage during the lab.

## Repository

https://github.com/piyush-319/KubeOps-Kubernetes-Lab
