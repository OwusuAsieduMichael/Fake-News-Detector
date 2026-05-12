# System architecture

## Design principles

- **Reliability first**: async pipelines, idempotent workers, dead-letter queues, circuit breakers
- **Transparency**: every public verdict links to evidence, model versions, and policy version
- **Explainability**: structured reason codes plus natural-language summaries
- **Abuse resistance**: dual-control overrides, immutable audit trail, separation of ingestion and adjudication roles
- **Scale**: stateless APIs, horizontal workers, read replicas, Elasticsearch for sub-second claim search

## High-level diagram

```mermaid
flowchart TB
  subgraph clients [Clients]
    Citizens[Public users]
    Analysts[Analysts]
    Partners[Media and government partners]
  end

  subgraph edge [Edge]
    WAF[WAF and DDoS protection]
    CDN[CDN]
    GW[API Gateway]
  end

  subgraph ingest [Ingestion]
    Conn[Source connectors]
    K[Kafka]
    Dedup[Deduplication and enrichment]
  end

  subgraph core [Core services]
    Claim[Claim service]
    Cred[Source credibility]
    Cross[Cross-verification]
    Trust[Trust score engine]
    Review[Human review]
    Alert[Alert engine]
    Search[Search API]
  end

  subgraph ai [AI plane]
    NLP[NLP claim extraction]
    Img[Image forensics]
    DF[Deepfake detection]
  end

  subgraph data [Data plane]
    PG[(PostgreSQL)]
    MG[(MongoDB)]
    RD[(Redis)]
    ES[(Elasticsearch)]
    OBJ[Object storage]
  end

  Citizens --> CDN --> WAF --> GW
  Analysts --> GW
  Partners --> GW

  Conn --> K --> Dedup --> Claim
  Claim --> NLP
  Claim --> Img
  Claim --> DF
  Claim --> Cred
  Claim --> Cross
  Cred --> Trust
  Cross --> Trust
  NLP --> Trust
  Img --> Trust
  DF --> Trust
  Trust --> Review
  Trust --> Alert
  Trust --> Search

  Claim --> PG
  Claim --> MG
  Trust --> PG
  Search --> ES
  Dedup --> RD
  Img --> OBJ
  DF --> OBJ
```

## Ingestion topology

```mermaid
flowchart LR
  FB[Facebook API] --> IC[Ingestion connectors]
  X[X API] --> IC
  TT[TikTok API] --> IC
  YT[YouTube API] --> IC
  RSS[RSS and Ghana media] --> IC
  WA[WhatsApp submissions] --> IC
  TG[Telegram] --> IC
  Forums[Public forums] --> IC
  IC --> K1[Kafka: raw-content]
  K1 --> Enrich[Metadata and attribution]
  Enrich --> K2[Kafka: normalized-content]
  K2 --> Dup[Duplicate detection]
  Dup --> K3[Kafka: claims-candidate]
```

Trusted Ghana sources (JoyNews, Citi Newsroom, Graphic Online, GBC, The Fourth Estate) and government verification feeds (Bank of Ghana, Electoral Commission, Ghana Police Service, Ghana Health Service) are registered as **tier-0** sources with signed webhook or RSS ingestion.

## Trust adjudication flow

```mermaid
sequenceDiagram
  participant U as User or connector
  participant G as API Gateway
  participant C as Claim service
  participant A as AI services
  participant V as Cross-verification
  participant T as Trust score engine
  participant R as Review service
  participant P as Public API

  U->>G: Submit link, text, image, or video
  G->>C: Create claim case
  C->>A: Extract claims, entities, patterns
  C->>V: Match trusted media and fact-check DBs
  A-->>C: NLP, forensics, deepfake signals
  V-->>C: Corroboration and contradictions
  C->>T: Aggregate signals with policy gates
  alt High impact or low confidence
    T->>R: Queue for analyst review
    R-->>T: Approve, override, or escalate
  end
  T->>P: Publish verdict with explanations
```

## Verdict policy

The trust engine applies **conservative labeling**:

| Condition | Maximum public label |
|-----------|----------------------|
| Breaking claim, no tier-0 corroboration | `unverified` |
| Strong contradiction + forensics hit | `likely_false` (not `verified_false` without human or tier-0) |
| Tier-0 government denial + forensic match | `verified_false` allowed |
| Tier-0 confirmation + independent media match | `verified_true` allowed |

`verified_*` labels require configured evidence thresholds and are blocked for automated-only paths when political sensitivity flags are set.

## Microservice map

| Service | Responsibility | Primary stores |
|---------|----------------|----------------|
| `api-gateway` | Auth, rate limits, routing, request audit | Redis |
| `ingestion-service` | Connectors, Kafka producers, dedup keys | MongoDB, Redis |
| `claim-service` | Claim lifecycle, case management | PostgreSQL, MongoDB |
| `source-credibility-service` | Domain and account trust scores | PostgreSQL |
| `verification-service` | Semantic match to media and fact-check corpora | Elasticsearch, PostgreSQL |
| `trust-score-service` | Policy aggregation, public verdict API | PostgreSQL, Redis |
| `review-service` | Analyst workflow, overrides, investigation logs | PostgreSQL |
| `alert-service` | Spike detection, partner notifications | PostgreSQL, Kafka |
| `search-service` | Sub-second claim search | Elasticsearch |
| `media-asset-service` | Uploads, virus scan hooks, signed URLs | Object storage, MongoDB |

AI plane (Python FastAPI): `nlp-service`, `image-forensics-service`, `deepfake-service`.

## Multi-region (Africa expansion)

- Active-active read path in Ghana (GCP `africa-south1` or AWS `af-south-1`)
- Kafka mirroring for ingestion; PostgreSQL primary in country of record
- Elasticsearch cross-cluster search for public discovery
- Model registry pinned per region for reproducibility

## Observability

- OpenTelemetry traces across gateway, Java services, and Python AI
- Prometheus metrics, Grafana dashboards, SLO burn alerts
- Structured JSON logs to centralized stack (see `docs/operations/MONITORING_AND_LOGGING.md`)
