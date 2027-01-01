 <p align="center">
  <img src="https://raw.githubusercontent.com/piyush-319/KubeOps-Kubernetes-Lab/main/docs/assets/kubeops-banner.gif" alt="KubeOps Banner" width="100%">
</p>

<h1 align="center">☸️ KubeOps — Kubernetes & DevOps Lab</h1>

<p align="center">
  <strong>Learn Kubernetes by Building, Deploying, Scaling, Securing, Monitoring & Automating.</strong>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Kubernetes-Implemented-326CE5?logo=kubernetes&logoColor=white">
  <img src="https://img.shields.io/badge/K3s-Running-FFC61A?logo=k3s&logoColor=black">
  <img src="https://img.shields.io/badge/AWS-EC2-FF9900?logo=amazonaws&logoColor=white">
  <img src="https://img.shields.io/badge/Docker-Containerized-2496ED?logo=docker&logoColor=white">
  <img src="https://img.shields.io/badge/Helm-Chart%20Based-0F1689?logo=helm&logoColor=white">
  <img src="https://img.shields.io/badge/Prometheus-Monitoring-E6522C?logo=prometheus&logoColor=white">
  <img src="https://img.shields.io/badge/Grafana-Dashboards-F46800?logo=grafana&logoColor=white">
  <img src="https://img.shields.io/badge/GitHub%20Actions-CI-2088FF?logo=githubactions&logoColor=white">
</p>

<p align="center">
  <a href="https://github.com/piyush-319/KubeOps-Kubernetes-Lab">📂 Repository</a> •
  <a href="docs/PROJECT-PLAN.md">📋 Project Roadmap</a> •
  <a href="#-architecture">🏗️ Architecture</a>
</p>

---

## 🌟 About the Project

**KubeOps** is a hands-on Kubernetes and DevOps implementation project built on an AWS EC2 instance using K3s.

The project uses a containerized online shopping application to explore real-world Kubernetes concepts and DevOps workflows.

The shopping application consists of a **Nginx frontend, FastAPI backend, and PostgreSQL database**. The primary objective is not application development; it is understanding how to deploy, operate, scale, secure, monitor, and automate containerized workloads using Kubernetes.

This project covers practical implementation of Kubernetes workloads, networking, persistent storage, autoscaling, security, Helm, observability, alerting, and CI automation.

## 🎯 Project Objectives

- ☸️ Deploy and manage applications using Kubernetes.
- 📦 Build and run Docker container images.
- 🌐 Configure Services, DNS, and Ingress networking.
- 💾 Implement persistent storage and StatefulSets.
- 🔄 Practise rolling updates, rollbacks, and self-healing.
- 📈 Configure resource requests, limits, and HPA.
- 🔐 Implement RBAC and NetworkPolicies.
- ⛵ Package applications using Helm.
- 📊 Monitor infrastructure and workloads using Prometheus and Grafana.
- 🚨 Configure application alerts and Telegram notifications.
- ⚙️ Automate validation and image builds using GitHub Actions.

## 🏗️ Architecture

<p align="center">
  <img src="https://img.shields.io/badge/Infrastructure-AWS%20EC2-orange?style=for-the-badge">
  <img src="https://img.shields.io/badge/Kubernetes-K3s-blue?style=for-the-badge&logo=kubernetes">
</p>

<p align="center">
  <img src="https://raw.githubusercontent.com/piyush-319/KubeOps-Kubernetes-Lab/main/docs/assets/kubeops-architecture-animated.svg" alt="Animated KubeOps AWS, K3s, application and observability architecture" width="100%">
</p>

<p align="center"><sub>Animated request paths across AWS EC2, K3s, Traefik, application services, PostgreSQL and monitoring.</sub></p>

### Architecture Components

| Component           | Responsibility                          |
| ------------------- | --------------------------------------- |
| AWS EC2             | Hosts the Kubernetes lab                |
| K3s                 | Lightweight Kubernetes distribution     |
| Traefik             | Ingress controller                      |
| Nginx               | Frontend web server                     |
| FastAPI             | Backend application                     |
| PostgreSQL          | Persistent application database         |
| Kubernetes Services | Internal application communication      |
| PVC / StatefulSet   | Persistent database storage             |
| Helm                | Application packaging and deployment    |
| Prometheus          | Metrics collection and alert evaluation |
| Grafana             | Monitoring dashboards                   |
| Blackbox Exporter   | HTTP endpoint health monitoring         |
| Alertmanager        | Alert routing and notifications         |
| Telegram            | Alert delivery                          |
| GitHub Actions      | Continuous integration                  |

## 🎬 Project Demo

https://github.com/user-attachments/assets/1e633939-2b8b-4dab-8ef4-2a3ceabb5db0

### Shopping Workflow

- **Add to Cart:** Add products to the cart and review selected items and quantities.
- **Checkout:** Complete the checkout flow and view the order confirmation.
- **Order History:** View previously placed orders retrieved from the application database.

## 🛒 Shopping Application Demo

The project includes a working shopping application deployed on Kubernetes.

### Application Walkthrough

<p align="center">
  <img src="docs/images/shopping-homepage.png" alt="KubeOps shopping application homepage" width="85%">
</p>

<p align="center"><sub>Shopping application homepage</sub></p>

<p align="center">
  <img src="docs/images/shopping-cart.png" alt="Shopping cart" width="85%">
</p>

<p align="center"><sub>Shopping cart</sub></p>

<p align="center">
  <img src="docs/images/checkout-confirmation.png" alt="Checkout confirmation" width="85%">
</p>

<p align="center"><sub>Checkout confirmation</sub></p>

<p align="center">
  <img src="docs/images/order-history.png" alt="Order history" width="85%">
</p>

<p align="center"><sub>Order history</sub></p>

## 🧰 Technology Stack

| Category          | Technologies                             |
| ----------------- | ---------------------------------------- |
| Cloud             | AWS EC2, Security Groups                 |
| OS                | Ubuntu Server                            |
| Containerization  | Docker                                   |
| Orchestration     | Kubernetes, K3s                          |
| CLI               | kubectl                                  |
| Frontend          | HTML, Nginx                              |
| Backend           | Python, FastAPI                          |
| Database          | PostgreSQL                               |
| Networking        | Services, Cluster DNS, Traefik Ingress   |
| Configuration     | ConfigMaps, Secrets                      |
| Storage           | PV, PVC, StatefulSet, local-path         |
| Scaling           | Metrics Server, HPA                      |
| Reliability       | Startup, Readiness, Liveness Probes      |
| Security          | RBAC, ServiceAccounts, NetworkPolicies   |
| Packaging         | Helm                                     |
| Monitoring        | Prometheus, Grafana                      |
| Health Monitoring | Blackbox Exporter                        |
| Alerting          | Prometheus Rules, Alertmanager, Telegram |
| CI                | GitHub Actions                           |
| Version Control   | Git, GitHub                              |

## ☸️ Kubernetes Concepts Implemented

|  # | Concept              | Practical Implementation                           |
| -: | -------------------- | -------------------------------------------------- |
| 01 | Cluster Fundamentals | K3s installation and cluster verification          |
| 02 | Namespaces           | Application isolation using `kubeops`              |
| 03 | Pods                 | Pod creation, inspection, logs and troubleshooting |
| 04 | Deployments          | Backend and frontend deployments                   |
| 05 | ReplicaSets          | Replica management                                 |
| 06 | Scaling              | Manual scaling and replica management              |
| 07 | Rolling Updates      | Backend image v1 to v2                             |
| 08 | Rollbacks            | Deployment revision rollback                       |
| 09 | Services             | Frontend, backend and PostgreSQL services          |
| 10 | Ingress              | Traefik-based HTTP routing                         |
| 11 | ConfigMaps           | Application and database configuration             |
| 12 | Secrets              | Database credentials and sensitive configuration   |
| 13 | Persistent Storage   | PVC and local-path storage                         |
| 14 | StatefulSets         | PostgreSQL StatefulSet and headless Service        |
| 15 | DaemonSets           | Node-level agent workload                          |
| 16 | Jobs                 | One-time Kubernetes Job                            |
| 17 | CronJobs             | Scheduled workload                                 |
| 18 | Probes               | Startup, Readiness and Liveness                    |
| 19 | Resource Management  | CPU and memory requests and limits                 |
| 20 | HPA                  | CPU-based Horizontal Pod Autoscaling               |
| 21 | RBAC                 | Role, ClusterRole and bindings                     |
| 22 | NetworkPolicies      | Pod communication restrictions                     |
| 23 | Helm                 | Custom KubeOps shopping application chart          |
| 24 | Monitoring           | Prometheus and Grafana                             |
| 25 | Blackbox Monitoring  | HTTP endpoint health checks                        |
| 26 | Alerting             | Application alert rules and Alertmanager           |
| 27 | Notifications        | Telegram firing and resolved alerts                |
| 28 | CI                   | GitHub Actions validation and Docker builds        |

### Kubernetes Lab Evidence

The following terminal captures provide additional evidence from the hands-on Kubernetes lab.

<p align="center">
  <img src="docs/images/kubernetes-terminal-01.png" alt="Kubernetes lab terminal output 1" width="85%">
</p>

<p align="center">
  <img src="docs/images/kubernetes-terminal-02.png" alt="Kubernetes lab terminal output 2" width="85%">
</p>

<p align="center">
  <img src="docs/images/kubernetes-terminal-03.png" alt="Kubernetes lab terminal output 3" width="85%">
</p>

<p align="center">
  <img src="docs/images/kubernetes-terminal-04.png" alt="Kubernetes lab terminal output 4" width="85%">
</p>

## 📈 Autoscaling & Resource Management

The backend Deployment is configured with CPU and memory resource requests and limits.

**HPA configuration:**

| Setting                | Configuration      |
| ---------------------- | ------------------ |
| Target workload        | Backend Deployment |
| Minimum replicas       | 2                  |
| Maximum replicas       | 5                  |
| CPU utilization target | 50%                |
| CPU request            | 100m               |
| Memory request         | 128Mi              |
| CPU limit              | 500m               |
| Memory limit           | 512Mi              |

HPA uses the Kubernetes Metrics Server to monitor CPU utilization and adjust the backend replica count.

## 🔐 Kubernetes Security

Security exercises implemented in the project:

- **RBAC:** Namespace-level Pod access and cluster-level Node read access.
- **ServiceAccounts:** Dedicated `monitoring-sa` identity.
- **Role and RoleBinding:** Controlled access to Pods.
- **ClusterRole and ClusterRoleBinding:** Read-only Node permissions.
- **NetworkPolicies:** Restrict communication between frontend, backend, PostgreSQL, and monitoring workloads.
- **Kubernetes Secrets:** Store sensitive application and database configuration.

## 📊 Monitoring & Alerting

The project includes a monitoring stack based on `kube-prometheus-stack`.

<p align="center">
  <img src="https://raw.githubusercontent.com/piyush-319/KubeOps-Kubernetes-Lab/main/docs/assets/kubeops-monitoring-flow-animated.svg" alt="Animated Prometheus Alertmanager and Telegram monitoring flow" width="100%">
</p>

### Grafana Dashboard Evidence

The following screenshots show Kubernetes resource usage and monitoring dashboards from the lab.

<p align="center">
  <img src="docs/images/grafana-cpu-dashboard.png" alt="Grafana CPU dashboard" width="48%">
  <img src="docs/images/grafana-memory-dashboard.png" alt="Grafana memory dashboard" width="48%">
</p>

<p align="center">
  <img src="docs/images/grafana-resource-dashboard.png" alt="Grafana resource dashboard" width="48%">
  <img src="docs/images/grafana-monitoring-dashboard.png" alt="Grafana monitoring dashboard" width="48%">
</p>

<p align="center">
  <img src="docs/images/grafana-dashboards.png" alt="Grafana dashboards list" width="75%">
</p>

| Tool              | Purpose                                   |
| ----------------- | ----------------------------------------- |
| Prometheus        | Metrics scraping and alert evaluation     |
| Grafana           | Visualization and dashboards              |
| Alertmanager      | Alert routing and notification management |
| Blackbox Exporter | HTTP endpoint availability checks         |
| Telegram Bot      | Real-time alert notifications             |

### Prometheus & Alertmanager Evidence

<p align="center">
  <img src="docs/images/prometheus-targets.png" alt="Prometheus scrape targets" width="85%">
</p>
<p align="center"><sub>Prometheus scrape targets</sub></p>

<p align="center">
  <img src="docs/images/prometheus-query.png" alt="Prometheus query interface" width="85%">
</p>
<p align="center"><sub>Prometheus query interface</sub></p>

<p align="center">
  <img src="docs/images/prometheus-alert-rules.png" alt="Prometheus alert rules" width="85%">
</p>
<p align="center"><sub>Configured Prometheus alert rules</sub></p>

<p align="center">
  <img src="docs/images/prometheus-alert-status.png" alt="Prometheus alert status" width="85%">
</p>
<p align="center"><sub>Prometheus alert status</sub></p>

<p align="center">
  <img src="docs/images/telegram-alert.png" alt="KubeOps Telegram alert notifications" width="85%">
</p>
<p align="center"><sub>Telegram alert notification delivery</sub></p>

### Application Alerts

The following custom backend alerts are configured:

- `KubeOpsBackendHighCPU`
- `KubeOpsBackendHighMemory`
- `KubeOpsBackendPodRestarting`
- `KubeOpsBackendReplicasUnavailable`
- `KubeOpsBackendHealthCheckFailed`

**Notification verification:** Telegram firing and resolved notifications were both tested successfully using a temporary synthetic test alert.

### Latest Lab Verification — 30 December 2026

The running lab was rechecked after updating the PostgreSQL credential and restarting the backend Deployment:

| Check | Result |
| ----- | ------ |
| Backend `/health` endpoint | `healthy` |
| Database connectivity | `connected` |
| Product API `/api/products` | HTTP response with all 4 sample products |
| Prometheus scrape targets | 14 / 14 active targets UP |
| Alertmanager health endpoint | `OK` |
| Blackbox HTTP probe | `UP` |
| Telegram firing and resolved delivery | Verified |

These are point-in-time checks from the single-node learning environment, not an availability or production-readiness guarantee.

## ⛵ Helm Deployment

A custom Helm chart is maintained at:

`helm/kubeops-shopping/`

The chart includes templates for:

- Backend Deployment and Service
- Frontend Deployment and Service
- PostgreSQL Deployment and Service
- Ingress
- Backend HPA

Helm values provide configurable application deployment settings.

### Helm Deployment Evidence

<p align="center">
  <img src="docs/images/helm-releases.png" alt="Deployed Helm releases across Kubernetes namespaces" width="100%">
</p>
<p align="center"><sub>Helm releases deployed across Kubernetes namespaces</sub></p>

<p align="center">
  <img src="docs/images/helm-chart-files.png" alt="KubeOps Helm chart files in GitHub" width="85%">
</p>
<p align="center"><sub>KubeOps Helm chart repository files</sub></p>


## ⚙️ GitHub Actions CI

Workflow location: `.github/workflows/ci.yml`

The pipeline runs automatically on pushes and pull requests targeting `main`.

<p align="center">
  <img src="https://raw.githubusercontent.com/piyush-319/KubeOps-Kubernetes-Lab/main/docs/assets/kubeops-ci-flow-animated.svg" alt="Animated GitHub Actions continuous integration workflow" width="100%">
</p>

**Current CI checks:**

1. Checkout repository.
2. Set up Python 3.12.
3. Install backend requirements.
4. Validate Python syntax.
5. Build backend Docker image.
6. Build frontend Docker image.
7. Validate Kubernetes YAML syntax.

<details> <summary><strong>View CI workflow</strong></summary>

```yaml
name: KubeOps CI

on:
  push:
    branches: [main]
  pull_request:
    branches: [main]

jobs:
  validate-and-build:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "3.12"
      - run: pip install -r shopping-app/backend/requirements.txt
      - run: python -m compileall -q shopping-app/backend/app
      - run: docker build -t kubeops-backend:ci ./shopping-app/backend
      - run: docker build -t kubeops-frontend:ci ./shopping-app/frontend
```

</details>

**Latest CI status:** Successfully executed and verified on GitHub Actions.

### Successful CI Run

<p align="center">
  <img src="docs/images/github-actions-ci.png" alt="Successful KubeOps GitHub Actions CI workflow run" width="100%">
</p>
<p align="center"><sub>Successful GitHub Actions CI workflow execution</sub></p>


> Note: The current pipeline performs continuous integration and image build validation. Automated deployment to a container registry or Kubernetes cluster is not yet part of this workflow.

## 📁 Repository Structure

```text
KubeOps-Kubernetes-Lab/
│
├── .github/
│   └── workflows/
│       └── ci.yml
│
├── shopping-app/
│   ├── frontend/
│   ├── backend/
│   └── database/
│
├── kubernetes/
│   ├── namespace/
│   ├── backend/
│   ├── frontend/
│   ├── database/
│   ├── ingress/
│   ├── autoscaling/
│   ├── statefulset/
│   ├── workloads/
│   │   ├── daemonset/
│   │   ├── jobs/
│   │   └── cronjob/
│   ├── rbac/
│   ├── networkpolicy/
│   └── monitoring/
│       ├── alertmanager/
│       ├── blackbox/
│       └── prometheus-rules/
│
├── helm/
│   └── kubeops-shopping/
│       ├── templates/
│       ├── Chart.yaml
│       └── values.yaml
│
├── docs/
│   ├── PROJECT-PLAN.md
│   ├── assets/
│   │   ├── kubeops-banner.svg
│   │   ├── kubeops-banner.gif
│   │   ├── kubeops-architecture-animated.svg
│   │   ├── kubeops-ci-flow-animated.svg
│   │   └── kubeops-monitoring-flow-animated.svg
│   └── images/
│       ├── telegram-alert.png
│       ├── shopping-homepage.png
│       ├── shopping-cart.png
│       ├── checkout-confirmation.png
│       ├── order-history.png
│       ├── kubernetes-terminal-01.png
│       ├── kubernetes-terminal-02.png
│       ├── kubernetes-terminal-03.png
│       ├── kubernetes-terminal-04.png
│       ├── grafana-cpu-dashboard.png
│       ├── grafana-memory-dashboard.png
│       ├── grafana-resource-dashboard.png
│       ├── grafana-dashboards.png
│       ├── grafana-monitoring-dashboard.png
│       ├── prometheus-targets.png
│       ├── prometheus-query.png
│       ├── prometheus-alert-rules.png
│       ├── prometheus-alert-status.png
│       ├── helm-releases.png
│       ├── helm-chart-files.png
│       └── github-actions-ci.png

├── scripts/
│   └── generate_banner_gif.py

├── monitoring-values.yaml
├── docker-compose.yml
├── .gitignore
└── README.md
```

## ☁️ Lab Environment

| Setting             | Value                 |
| ------------------- | --------------------- |
| Cloud Provider      | AWS                   |
| Region              | Mumbai (`ap-south-1`) |
| Compute             | EC2 `t3.large`        |
| CPU                 | 2 vCPU                |
| Memory              | 8 GiB                 |
| OS                  | Ubuntu                |
| Kubernetes          | K3s                   |
| Kubernetes version  | `v1.37.4+k3s1`        |
| Ingress Controller  | Traefik               |
| Database            | PostgreSQL            |
| Storage Provisioner | local-path            |

This is a single-node learning lab, not a production high-availability Kubernetes cluster.

## 🚀 Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/piyush-319/KubeOps-Kubernetes-Lab.git
cd KubeOps-Kubernetes-Lab
```

### 2. Inspect the Kubernetes cluster

On the configured K3s host:

```bash
sudo kubectl get nodes -o wide
```

### 3. Inspect application resources

```bash
sudo kubectl get all -n kubeops
```

### 4. Check autoscaling

```bash
sudo kubectl get hpa -n kubeops
```

### 5. Check persistent storage

```bash
sudo kubectl get pvc -n kubeops
```

### 6. Check monitoring resources

```bash
sudo kubectl get pods -n monitoring
```

### 7. Inspect Helm releases

```bash
helm list -A
```

For detailed implementation steps, see the [Project Roadmap](docs/PROJECT-PLAN.md).

## 📊 Project Progress

| Milestone                                   | Status                |
| ------------------------------------------- | --------------------- |
| Repository and project structure            | ✅ Complete            |
| Shopping application containerization       | ✅ Complete            |
| AWS EC2 and K3s setup                       | ✅ Complete            |
| Kubernetes deployments and Services         | ✅ Complete            |
| Ingress and application networking          | ✅ Complete            |
| ConfigMaps, Secrets and persistent storage  | ✅ Complete            |
| StatefulSets, DaemonSets, Jobs and CronJobs | ✅ Complete            |
| Rolling updates and rollbacks               | ✅ Complete            |
| Health probes and resource management       | ✅ Complete            |
| HPA autoscaling                             | ✅ Complete            |
| RBAC and NetworkPolicies                    | ✅ Complete            |
| Helm chart                                  | ✅ Implemented         |
| Prometheus and Grafana                      | ✅ Implemented         |
| Blackbox HTTP monitoring                    | ✅ Implemented         |
| Alertmanager and Telegram notifications     | ✅ Verified            |
| GitHub Actions CI                           | ✅ Verified            |
| Final documentation and testing             | ✅ Complete            |
| Automated CD deployment                     | 🔜 Future Enhancement |

## 🔐 Security & Cost Practices

- Never commit populated `.env` files, passwords, tokens, private keys, or kubeconfig files.
- Use GitHub Actions Secrets for CI/CD credentials.
- Kubernetes Secret values are not automatically encrypted merely because they are base64 encoded.
- Restrict SSH access through Security Groups.
- Avoid publicly exposing the Kubernetes API.
- Monitor AWS credit usage and EC2 running time.
- Keep this project separate from other development projects.
- This lab is intended for learning, not production deployment.

## 📚 Documentation & Resources

- [Implementation Roadmap](docs/PROJECT-PLAN.md)
- [GitHub Repository](https://github.com/piyush-319/KubeOps-Kubernetes-Lab)
- [Kubernetes Documentation](https://kubernetes.io/docs/)
- [K3s Documentation](https://docs.k3s.io/)
- [Helm Documentation](https://helm.sh/docs/)
- [Prometheus Documentation](https://prometheus.io/docs/)
- [Grafana Documentation](https://grafana.com/docs/)
- [GitHub Actions Documentation](https://docs.github.com/en/actions)

---

<p align="center">   <strong>⚙️ KubeOps — Learn Kubernetes by Doing, Not Just Watching.</strong> </p>

<p align="center">   Build It • Deploy It • Scale It • Secure It • Monitor It • Automate It </p>

<p align="center">   ⭐ If you find this project useful, consider giving the repository a star! </p>
