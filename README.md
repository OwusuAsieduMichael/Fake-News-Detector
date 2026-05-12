# Ghana Digital Trust Platform (GDTP)

National-scale misinformation detection and verification infrastructure for Ghana, designed for transparency, explainability, and resistance to political abuse.

## Product scope

The platform verifies viral claims, detects fake news and manipulated media, and publishes calibrated trust scores for citizens, media houses, institutions, and government agencies.

Verdicts are never binary on breaking news. Outputs use five calibrated labels:

- `verified_false`
- `likely_false`
- `unverified`
- `likely_true`
- `verified_true`

Each verdict includes confidence, explanation score, and human-readable reasons.

## Repository layout

| Path | Purpose |
|------|---------|
| `docs/` | Architecture, API, security, deployment, testing |
| `services/` | Spring Boot microservices |
| `ai/` | Python FastAPI inference services |
| `apps/` | Next.js public portal and analyst dashboard |
| `schemas/` | PostgreSQL, MongoDB, Elasticsearch definitions |
| `infrastructure/` | Docker Compose, Kubernetes, Terraform |
| `tests/` | Cross-service integration and load harness |
| `legacy/ml-demo/` | Archived TF-IDF demo (not part of production path) |

## Core modules

1. Multi-source ingestion (Kafka, connectors, deduplication)
2. Multilingual NLP claim extraction (English, Twi, Ga, Ewe, Hausa, Ghanaian Pidgin)
3. Source credibility scoring
4. Cross-verification against trusted media, government sources, and fact-check databases
5. Image forensics and reverse search orchestration
6. Deepfake detection
7. Trust score aggregation with policy gates
8. Human review workflow
9. Public verification portal
10. Alert engine for viral misinformation spikes

## Local development

Prerequisites: Docker Desktop, JDK 21, Node.js 20+, Python 3.11+, Maven 3.9+.

```bash
docker compose -f infrastructure/docker/docker-compose.yml up -d
```

Start representative services:

```bash
# API gateway
mvn -f services/pom.xml -pl api-gateway -am spring-boot:run

# NLP service
cd ai/nlp-service && pip install -r requirements.txt && uvicorn app.main:app --reload --port 8101

# Public portal
cd apps/portal && npm install && npm run dev
```

OpenAPI specs live under `docs/api/`. System design details are in `docs/architecture/SYSTEM_ARCHITECTURE.md`.

## Compliance and safety

- Ghana Data Protection Act–aligned data minimization and retention
- GDPR-like privacy controls for cross-border expansion
- Immutable audit logs and dual-control overrides for high-impact verdict changes
- Rate limiting, RBAC, encryption in transit and at rest

## Status

This repository is an enterprise scaffold: contracts, service boundaries, infrastructure, and documentation are production-oriented; external API credentials and trained model weights are environment-specific.
