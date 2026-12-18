<p align="center">
  <img src="docs/assets/kubeops-banner.svg" alt="KubeOps — Kubernetes Deployment and Monitoring Lab" width="100%">
</p>

<p align="center">
  <b>🚀 Learn Kubernetes by building, deploying, scaling, monitoring and automating a real workload.</b>
</p>

<p align="center">
  <img alt="Kubernetes" src="https://img.shields.io/badge/Kubernetes-Learning%20Lab-326CE5?logo=kubernetes&logoColor=white">
  <img alt="K3s" src="https://img.shields.io/badge/K3s-Planned-FFC61A?logo=k3s&logoColor=black">
  <img alt="AWS" src="https://img.shields.io/badge/AWS-EC2%20Lab-FF9900?logo=amazonaws&logoColor=white">
  <img alt="Docker" src="https://img.shields.io/badge/Docker-Containers-2496ED?logo=docker&logoColor=white">
  <img alt="Helm" src="https://img.shields.io/badge/Helm-Planned-0F1689?logo=helm&logoColor=white">
  <img alt="Prometheus" src="https://img.shields.io/badge/Prometheus-Planned-E6522C?logo=prometheus&logoColor=white">
  <img alt="Grafana" src="https://img.shields.io/badge/Grafana-Planned-F46800?logo=grafana&logoColor=white">
</p>

<p align="center">
  <a href="https://github.com/piyush-319/KubeOps-Kubernetes-Lab">GitHub Repository</a> •
  <a href="docs/PROJECT-PLAN.md">Implementation Roadmap</a> •
  <a href="docs/">Documentation</a>
</p>

---

## 🌟 Project Overview

**KubeOps** is a hands-on Kubernetes and DevOps learning lab built around a lightweight online shopping application.

The shopping application is intentionally kept simple. The real focus is to understand Kubernetes in practice: deploy workloads, expose services, manage configuration and storage, scale applications, troubleshoot failures, monitor cluster health, and automate deployments.

This repository brings the application and its Kubernetes/DevOps implementation together in **one organized GitHub monorepo**, with dedicated folders for each area.

> 🧪 **Current stage:** Repository foundation and project artwork are ready. AWS infrastructure and Kubernetes implementation are still planned. Progress will be updated only after practical verification.

## 🎯 What We're Building

- 🛒 A small shopping application with a frontend, FastAPI backend, and PostgreSQL.
- ☸️ A single-node K3s Kubernetes lab on AWS EC2.
- 📦 Containerized application components and Kubernetes deployments.
- 🌐 Service networking, DNS, and Ingress-based access.
- 💾 Persistent database storage using StatefulSets and PVCs.
- 📈 Scaling, resource management, health probes, and self-healing.
- 🔐 Kubernetes security using Secrets, RBAC, ServiceAccounts, and NetworkPolicies.
- ⛵ Helm packaging for repeatable deployments.
- 📊 Prometheus and Grafana for monitoring and dashboards.
- 🔄 GitHub Actions CI/CD for image builds and deployment automation.

## 🏗️ Target Architecture

~~~text
                         👨‍💻 Developer
                              |
                         git push
                              |
                              v
                    🐙 GitHub Repository
                              |
                       GitHub Actions
                              |
                       Build & Publish
                              |
                              v
                     📦 Container Registry
                              |
                              v
🌍 Internet ---> K3s Ingress (Traefik)
                       |
             +---------+----------+
             |                    |
             v                    v
      Frontend Service       Backend Service
             |                    |
          Frontend Pod         FastAPI Pod
                                  |
                                  v
                           PostgreSQL Service
                                  |
                                  v
                         PostgreSQL StatefulSet
                                  |
                                  v
                              PVC / PV

       K3s + Application Metrics
                   |
                   v
              Prometheus
                   |
                   v
                Grafana
~~~

*This is the planned architecture, not a claim that these components are already deployed.*

## 🧰 Technology Stack

| Area | Planned technologies |
|---|---|
| Cloud infrastructure | AWS EC2, Security Groups |
| Operating system | Ubuntu Server 24.04 LTS |
| Kubernetes | K3s, kubectl |
| Containers | Container images, containerd |
| Frontend | Lightweight web frontend, Nginx |
| Backend | Python, FastAPI |
| Database | PostgreSQL |
| Networking | ClusterIP, NodePort concepts, Traefik Ingress, DNS |
| Configuration | ConfigMaps, Kubernetes Secrets |
| Storage | PV, PVC, StorageClass, StatefulSet |
| Scaling & health | Metrics Server, HPA, probes, resource requests/limits |
| Security | RBAC, ServiceAccounts, NetworkPolicies |
| Packaging | Helm |
| Monitoring | Prometheus, Grafana |
| CI/CD | GitHub Actions, container registry |
| Version control | Git, GitHub |

## ☸️ Kubernetes Learning Roadmap

| # | Topic | What We'll Practise |
|---:|---|---|
| 01 | Fundamentals | Cluster architecture, nodes, namespaces, kubectl |
| 02 | Pods | Create, inspect, logs, events, lifecycle |
| 03 | Deployments | ReplicaSets, rolling updates, rollbacks, scaling |
| 04 | Services | ClusterIP, NodePort, service discovery, DNS |
| 05 | Ingress | Ingress controller and external HTTP routing |
| 06 | Configuration | ConfigMaps, Secrets, environment variables |
| 07 | Storage | PV, PVC, StorageClasses, persistent data |
| 08 | Stateful workloads | PostgreSQL StatefulSet and stable storage |
| 09 | Other workloads | DaemonSets, Jobs, CronJobs |
| 10 | Reliability | Readiness, liveness, startup probes, self-healing |
| 11 | Scaling | Requests, limits, Metrics Server, HPA |
| 12 | Security | ServiceAccounts, RBAC, NetworkPolicies |
| 13 | Helm | Charts, values, releases, upgrades, rollback |
| 14 | Monitoring | Prometheus, Grafana, metrics and dashboards |
| 15 | CI/CD | GitHub Actions, image publishing, automated deployment |

## 📁 Repository Structure

~~~text
KubeOps-Kubernetes-Lab/
│
├── shopping-app/                 # Sample shopping application
│   ├── frontend/
│   ├── backend/                   # FastAPI application
│   └── database/                  # Database initialization
│
├── kubernetes/                    # Kubernetes hands-on manifests
│   ├── fundamentals/
│   ├── pods/
│   ├── deployments/
│   ├── replicasets/
│   ├── services/
│   ├── ingress/
│   ├── configmaps/
│   ├── secrets/
│   ├── storage/
│   ├── statefulsets/
│   ├── daemonsets/
│   ├── jobs/
│   ├── cronjobs/
│   ├── autoscaling/
│   ├── probes/
│   ├── rbac/
│   └── network-policies/
│
├── helm/
│   └── kubeops/                   # Application Helm chart
│
├── monitoring/
│   ├── prometheus/
│   └── grafana/
│
├── cicd/
│   └── github-actions/
│
├── docs/
│   ├── PROJECT-PLAN.md
│   └── assets/
│       └── kubeops-banner.svg
│
├── screenshots/                  # Genuine implementation evidence
├── .gitignore
└── README.md
~~~

Folders and manifests will be added as their corresponding milestones are implemented.

## ☁️ Planned Lab Environment

| Component | Plan |
|---|---|
| Cloud provider | AWS |
| Region | Mumbai — ap-south-1 |
| Compute | EC2 lab instance (instance type to be confirmed) |
| Operating system | Ubuntu Server 24.04 LTS |
| Kubernetes distribution | Single-node K3s |
| Ingress | K3s bundled Traefik |
| Database | PostgreSQL inside Kubernetes |
| Storage | K3s local-path provisioner for the lab |

💡 The lab is designed to avoid unnecessary managed services and keep costs controlled. Instance availability, current pricing, credit eligibility, and security settings will be checked before provisioning. No EC2 instance or cluster has been created yet.

## 📊 Project Progress

| Milestone | Status |
|---|---|
| GitHub repository created | ✅ Complete |
| Initial README and project roadmap | ✅ Complete |
| README banner artwork | ✅ Complete |
| AWS lab infrastructure | ⏳ Planned |
| K3s installation and verification | ⏳ Planned |
| Shopping application | ⏳ Planned |
| Kubernetes workload & networking exercises | ⏳ Planned |
| Storage, scaling & security exercises | ⏳ Planned |
| Helm deployment | ⏳ Planned |
| Prometheus & Grafana | ⏳ Planned |
| GitHub Actions CI/CD | ⏳ Planned |
| Final testing and documentation | ⏳ Planned |

**Progress rule:** A feature moves to complete only after it has been implemented and verified. Screenshots and test evidence will be added as we go.

## 🚀 Getting Started

The repository is currently in its setup stage. Practical setup instructions will be documented with each milestone.

The planned workflow is:

1. Prepare a dedicated AWS EC2 lab host.
2. Install K3s and verify the Kubernetes node.
3. Learn Kubernetes fundamentals with small hands-on exercises.
4. Deploy the sample shopping application.
5. Add storage, scaling, security, Helm, and monitoring.
6. Automate build and deployment using GitHub Actions.

Follow the [Implementation Roadmap](docs/PROJECT-PLAN.md) for milestone-level progress.

## 🔐 Security & Cost Practices

- Never commit populated .env files, passwords, tokens, private keys, or kubeconfig files.
- Use GitHub Actions Secrets for CI/CD credentials.
- Use Kubernetes Secrets for cluster exercises; do not treat base64 encoding as encryption.
- Restrict SSH access to your own IP address.
- Do not expose the Kubernetes API port publicly.
- Review AWS billing, resource usage, and credit eligibility regularly.
- Keep this lab's infrastructure and credentials separate from other projects.

## 📸 Screenshots & Demo

Implementation screenshots, terminal verification, Kubernetes dashboards, and monitoring views will be added here as the project progresses.

<p align="center">
  <i>📷 Real deployment evidence coming after the lab is running.</i>
</p>

## 📚 Documentation

- [Implementation Roadmap](docs/PROJECT-PLAN.md)
- [Project Repository](https://github.com/piyush-319/KubeOps-Kubernetes-Lab)

More guides and troubleshooting notes will be added during implementation.

---

<p align="center">
  <b>⚙️ KubeOps — Learn Kubernetes by doing, not just watching.</b>
  <br>
  <sub>Build it • Deploy it • Break it • Fix it • Monitor it • Automate it</sub>
</p>

<p align="center">
  ⭐ If this learning lab is useful, consider giving the repository a star!
</p>
