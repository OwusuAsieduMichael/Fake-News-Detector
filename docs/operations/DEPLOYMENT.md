# Deployment and infrastructure

## Environments

`dev` → `staging` → `prod` with separate Kafka clusters and database instances. No production data in dev.

## Local

`infrastructure/docker/docker-compose.yml` provides PostgreSQL, MongoDB, Redis, Elasticsearch, Kafka (KRaft), and optional service containers.

## Kubernetes

Manifests under `infrastructure/kubernetes/`:

- Namespace `gdtp`
- Deployments per microservice and AI service
- HPA on CPU and custom metrics (Kafka lag)
- Ingress with TLS via cert-manager
- NetworkPolicies: AI plane only reachable from claim and trust services

## Cloud (AWS or GCP)

Terraform modules (skeleton in `infrastructure/terraform/`):

- Regional VPC, private subnets for data plane
- Managed Kafka (MSK / Confluent) or self-hosted on K8s
- RDS PostgreSQL Multi-AZ, MongoDB Atlas, ElastiCache Redis
- S3 / GCS for media
- EKS / GKE node pools: `general`, `gpu-inference`

## CI/CD

GitHub Actions (`.github/workflows/ci.yml`):

- Lint and test on PR
- Build and push container images to registry
- Deploy to staging on `main`; prod via manual approval workflow

## Disaster recovery

- PostgreSQL PITR; cross-region read replica for public search
- Kafka topic replication factor ≥ 3 in prod
- RTO 4h / RPO 15m targets for national deployment (tune per contract)
