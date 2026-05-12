# Monitoring and logging

## Metrics (Prometheus)

- `gdtp_verify_requests_total`, latency histograms by route
- `gdtp_kafka_consumer_lag` per topic
- `gdtp_verdict_published_total` by label
- `gdtp_review_queue_depth`, time-to-decision
- AI: `gdtp_model_inference_seconds`, GPU utilization

## SLOs (initial)

| SLI | Target |
|-----|--------|
| Public verify API availability | 99.9% |
| Published case read p95 | < 300 ms |
| Search p95 | < 500 ms |
| Ingestion to first automated score p95 | < 120 s (non-breaking) |

## Logging

- JSON structured logs: `timestamp`, `level`, `service`, `traceId`, `spanId`, `requestId`, `userId` (hashed when public)
- Centralized: OpenSearch / Elasticsearch or cloud logging; 90-day hot, cold archive per compliance
- PII scrubbing in log pipeline

## Tracing

OpenTelemetry instrumentation in Spring Boot and FastAPI; propagate `traceparent` from gateway.

## Alerting

- PagerDuty / on-call for SLO burn, Kafka lag, DB replication lag
- `#gdtp-ops` Slack for non-pageable anomalies

## Dashboards

Grafana boards: ingestion health, trust pipeline, review backlog, security (rate limit spikes, failed auth).
