# KubeOps Implementation Roadmap

## Working rules

1. Keep the shopping application intentionally small; Kubernetes is the main learning objective.
2. Implement one milestone at a time and verify each change.
3. Run commands one at a time and inspect the output before continuing.
4. Commit and push meaningful progress throughout the project.
5. Never commit credentials, populated environment files, private keys, or kubeconfig files.
6. Keep KubeOps infrastructure and credentials separate from every other project.

## Milestones

### 0 — Repository foundation
- [x] Initialize README
- [x] Add .gitignore
- [x] Add this implementation roadmap

### 1 — Lab infrastructure
- [x] Review AWS region, instance availability, pricing, and credit eligibility
- [x] Create a dedicated Ubuntu EC2 lab host
- [x] Configure the EC2 security group
- [x] Connect over SSH
- [x] Install K3s
- [x] Verify node readiness and kubectl access

### 2 — Kubernetes fundamentals
- [x] Inspect cluster and node information
- [x] Create a project namespace
- [x] Run and inspect Pods
- [x] Review Pod logs, events, and lifecycle
- [x] Deploy applications using Deployments
- [x] Inspect ReplicaSets and test replica scaling
- [x] Expose applications with Services
- [x] Configure Ingress and test external access
- [x] Practise rolling updates and rollbacks

### 3 — Application workload
- [x] Create the shopping frontend
- [x] Create a FastAPI backend with health and product endpoints
- [x] Containerize application components
- [ ] Publish application images to a public container registry as a documented release workflow
- [x] Deploy frontend and backend to Kubernetes
- [x] Verify service-to-service communication

### 4 — Configuration and persistent data
- [x] Configure application settings with ConfigMaps
- [x] Practise Kubernetes Secrets without committing secret values
- [x] Configure PV, PVC, and StorageClass
- [x] Deploy PostgreSQL using a StatefulSet and persistent storage
- [x] Verify database-backed application behaviour

### 5 — Workloads, reliability, and scaling
- [x] Practise DaemonSets
- [x] Practise Jobs and CronJobs
- [x] Configure readiness, liveness, and startup probes
- [x] Set CPU and memory requests/limits
- [x] Install and verify Metrics Server
- [x] Configure and test HPA
- [x] Verify workload health and replica recovery

### 6 — Cluster security
- [x] Create a ServiceAccount
- [x] Practise Roles, ClusterRoles, and bindings
- [x] Verify scoped RBAC permissions
- [x] Configure and test NetworkPolicies

### 7 — Packaging and observability
- [x] Create a Helm chart
- [x] Install, inspect, and upgrade Helm releases
- [x] Deploy Prometheus
- [x] Deploy Grafana
- [x] Configure monitoring dashboards
- [x] Verify cluster and application metrics
- [x] Configure Prometheus alert rules and Alertmanager
- [x] Verify Telegram firing and resolved notifications
- [x] Configure Blackbox HTTP health monitoring

### 8 — CI/CD
- [x] Add GitHub Actions workflow
- [x] Build backend and frontend container images in CI
- [x] Validate Python code and Kubernetes YAML in CI
- [ ] Publish images from CI to a container registry
- [ ] Deploy an updated image to K3s automatically
- [ ] Verify an automated deployment rollout

### 9 — Final evidence and showcase
- [ ] Run one final end-to-end cluster verification and cleanup
- [x] Document setup and useful commands in the README
- [x] Capture genuine application, Kubernetes, and monitoring screenshots
- [x] Add the shopping application demo video to the README
- [ ] Publish the final project showcase on LinkedIn

## Completion standard

A task is checked only when its implementation or behaviour has been verified. The current GitHub Actions workflow provides CI validation and Docker image builds; automated registry publishing and Kubernetes deployment remain future work. This project is a single-node K3s learning lab, not a production high-availability cluster.
