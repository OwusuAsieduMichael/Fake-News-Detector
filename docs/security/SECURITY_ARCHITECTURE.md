# Security architecture

## Threat model (summary)

- DDoS and scraping at public edge
- Credential stuffing on analyst accounts
- Insider override of verdicts for political gain
- Poisoning of ingestion or training data
- PII leakage from WhatsApp submissions

## Controls

| Layer | Control |
|-------|---------|
| Edge | WAF, DDoS protection (Cloudflare / cloud shield), geo fencing optional |
| Gateway | JWT validation, API keys, rate limits, request size caps |
| Services | mTLS, RBAC, least-privilege service accounts |
| Data | AES-256 at rest, TLS 1.3 in transit, field-level encryption for sensitive PII |
| Audit | Append-only `audit_events`, hash-chained exports for regulators |
| Overrides | Dual-control for `verified_*` on election-tagged cases; supervisor approval |

## Anti-political tampering

- Separation of duties: connectors cannot publish verdicts
- Policy engine version pinned on every verdict; changes require change advisory board record
- Automated labels capped at `likely_*` without corroboration rules (see system architecture)
- All analyst overrides visible on public case history with redacted internal notes option

## Secrets

- Vault or cloud secrets manager; no secrets in images
- Short-lived workload identity for Kafka, DB, object storage

## Compliance alignment

- Ghana Data Protection Act: lawful basis, retention schedules, data subject requests
- GDPR-like rights for EU diaspora users if extended
- Moderation transparency reports (quarterly aggregate statistics)
