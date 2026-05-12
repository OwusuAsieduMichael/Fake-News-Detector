# Database schema

## PostgreSQL (transactional core)

Authoritative for identities, verdicts, audit, and workflow state.

### `organizations`

| Column | Type | Notes |
|--------|------|-------|
| id | UUID PK | |
| name | TEXT | Media house, ministry, NGO |
| org_type | TEXT | `media`, `government`, `bank`, `telecom`, `ngo` |
| verification_tier | SMALLINT | 0 = highest trust |
| created_at | TIMESTAMPTZ | |

### `sources`

| Column | Type | Notes |
|--------|------|-------|
| id | UUID PK | |
| organization_id | UUID FK | Nullable for anonymous social accounts |
| platform | TEXT | `web`, `facebook`, `x`, `tiktok`, `youtube`, `whatsapp` |
| external_id | TEXT | Platform-native identifier |
| domain | TEXT | For web sources |
| credibility_score | NUMERIC(5,4) | 0–1, maintained by credibility service |
| metadata | JSONB | Ownership, domain age, history |

### `claim_cases`

| Column | Type | Notes |
|--------|------|-------|
| id | UUID PK | Public case identifier |
| status | TEXT | `open`, `processing`, `awaiting_review`, `published`, `archived` |
| sensitivity | TEXT | `standard`, `election`, `health`, `financial` |
| language | TEXT | ISO code |
| submitted_via | TEXT | `portal`, `whatsapp`, `connector` |
| created_at | TIMESTAMPTZ | |
| published_at | TIMESTAMPTZ | |

### `claims`

| Column | Type | Notes |
|--------|------|-------|
| id | UUID PK | |
| case_id | UUID FK | |
| normalized_text | TEXT | Canonical claim text |
| claim_hash | TEXT UNIQUE | Dedup fingerprint |
| entities | JSONB | NER output |
| patterns | JSONB | Clickbait, urgency flags |
| extracted_at | TIMESTAMPTZ | |

### `evidence_items`

| Column | Type | Notes |
|--------|------|-------|
| id | UUID PK | |
| case_id | UUID FK | |
| evidence_type | TEXT | `article`, `screenshot`, `video`, `government_feed` |
| source_id | UUID FK | |
| url | TEXT | |
| storage_key | TEXT | Object storage |
| captured_at | TIMESTAMPTZ | |

### `verdicts`

| Column | Type | Notes |
|--------|------|-------|
| id | UUID PK | |
| case_id | UUID FK | |
| label | TEXT | Five-label enum |
| fake_probability | NUMERIC(5,4) | Calibrated 0–1 |
| confidence | NUMERIC(5,4) | |
| explanation_score | NUMERIC(5,4) | Coverage of reason codes |
| policy_version | TEXT | |
| model_bundle_version | TEXT | |
| is_automated | BOOLEAN | |
| published | BOOLEAN | |
| created_at | TIMESTAMPTZ | |

### `verdict_reasons`

| Column | Type | Notes |
|--------|------|-------|
| id | UUID PK | |
| verdict_id | UUID FK | |
| code | TEXT | e.g. `NO_TIER0_CONFIRMATION` |
| summary | TEXT | Citizen-facing explanation |
| weight | NUMERIC(5,4) | |

### `review_tasks`

| Column | Type | Notes |
|--------|------|-------|
| id | UUID PK | |
| case_id | UUID FK | |
| priority | SMALLINT | |
| assigned_to | UUID FK | Analyst user |
| decision | TEXT | `approve`, `reject`, `override` |
| override_label | TEXT | Nullable |
| notes | TEXT | Investigation log |
| decided_at | TIMESTAMPTZ | |

### `audit_events`

| Column | Type | Notes |
|--------|------|-------|
| id | BIGSERIAL PK | Append-only |
| actor_id | UUID | |
| actor_role | TEXT | |
| action | TEXT | |
| resource_type | TEXT | |
| resource_id | UUID | |
| payload | JSONB | Redacted |
| ip_hash | TEXT | |
| created_at | TIMESTAMPTZ | Immutable |

### `alert_subscriptions` / `alert_dispatches`

Partner and citizen notification preferences with channel, threshold, and delivery audit.

SQL migrations: `schemas/postgresql/V001__initial_schema.sql`.

## MongoDB (raw and semi-structured)

| Collection | Purpose |
|------------|---------|
| `ingestion_raw` | Original payloads, connector metadata, retention TTL |
| `connector_cursors` | API pagination state |
| `nlp_artifacts` | Token spans, multilingual segments |
| `forensics_artifacts` | Perceptual hashes, reverse-search snapshots |
| `whatsapp_submissions` | Forward metadata (minimized PII) |

## Redis

- Rate limit counters per API key and IP
- Dedup bloom filters and claim-hash cache
- Hot verdict cache for portal reads
- Distributed locks for review assignment

## Elasticsearch

Index `claims_v1`:

- `claim_text`, `headline`, `entities`, `topics`, `regions`
- `verdict_label`, `published_at`, `source_domain`
- Dense vector field `claim_embedding` for semantic search

Index `sources_v1` for credibility browsing and admin tooling.

## Retention

- Raw social payloads: 90 days default (configurable)
- Published verdicts: indefinite with version history
- Audit logs: 7 years minimum for government-facing deployments
