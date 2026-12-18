# KubeOps Implementation Roadmap

## Working rules

1. Keep the shopping application intentionally small; Kubernetes is the main learning objective.
2. Implement one milestone at a time.
3. Explain each Kubernetes resource before applying it: what it is, why it is used, and how to verify it.
4. Run commands one at a time and inspect the output before continuing.
5. Commit and push meaningful progress throughout the project.
6. Never commit credentials, populated environment files, private keys, or kubeconfig files.
7. Keep KubeOps infrastructure and credentials separate from every other project.

## Milestones

### 0 — Repository foundation
- [x] Initialize README
- [x] Add .gitignore
- [ ] Add this implementation roadmap

### 1 — Lab infrastructure
- [ ] Review AWS region, instance availability, current pricing, and credit eligibility
- [ ] Create a dedicated Ubuntu EC2 lab host
- [ ] Configure a restrictive security group
- [ ] Connect over SSH
- [ ] Install K3s
- [ ] Verify node readiness and kubectl access

### 2 — Kubernetes fundamentals
- [ ] Inspect cluster and node information
- [ ] Create a project namespace
- [ ] Run and inspect a Pod
- [ ] Review Pod logs, events, and lifecycle
- [ ] Deploy an application using a Deployment
- [ ] Inspect ReplicaSets and test replica scaling
- [ ] Expose the application with a Service
- [ ] Configure Ingress and test external access

### 3 — Application workload
- [ ] Create a small frontend
- [ ] Create a small FastAPI backend with health and sample endpoints
- [ ] Containerize application components
- [ ] Publish images to a registry
- [ ] Deploy frontend and backend to Kubernetes
- [ ] Verify service-to-service communication

### 4 — Configuration and persistent data
- [ ] Configure application settings with ConfigMaps
- [ ] Practise Kubernetes Secrets without committing secret values
- [ ] Understand PV, PVC, and StorageClass
- [ ] Deploy PostgreSQL using a StatefulSet and persistent storage
- [ ] Verify database persistence after Pod replacement

### 5 — Workloads, reliability, and scaling
- [ ] Practise DaemonSets
- [ ] Practise Jobs and CronJobs
- [ ] Configure readiness, liveness, and startup probes
- [ ] Set CPU and memory requests/limits
- [ ] Install or verify Metrics Server
- [ ] Configure and test HPA
- [ ] Observe self-healing and rescheduling behaviour

### 6 — Cluster security
- [ ] Create a ServiceAccount
- [ ] Practise Roles, ClusterRoles, and bindings
- [ ] Verify least-privilege access
- [ ] Configure and test NetworkPolicies where supported

### 7 — Packaging and observability
- [ ] Create a Helm chart
- [ ] Install, inspect, upgrade, and roll back a release
- [ ] Deploy Prometheus
- [ ] Deploy Grafana
- [ ] Build a useful monitoring dashboard
- [ ] Verify cluster and application metrics

### 8 — CI/CD
- [ ] Add GitHub Actions workflow
- [ ] Build and publish container images
- [ ] Store deployment credentials only in GitHub Actions Secrets
- [ ] Deploy an updated image to K3s
- [ ] Verify rollout and application health

### 9 — Final evidence and showcase
- [ ] Run end-to-end verification
- [ ] Document setup and useful commands
- [ ] Capture genuine screenshots
- [ ] Publish milestone LinkedIn updates
- [ ] Publish final project showcase

## Completion standard

A milestone is complete only when the relevant resource or workflow has been applied successfully and its behaviour has been verified. Planned items are not presented as implemented features.
