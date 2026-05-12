# API documentation

Canonical contract: [`openapi.yaml`](./openapi.yaml).

## Authentication

- **Public portal**: API keys for anonymous rate-limited verification; optional citizen accounts for history
- **Analyst dashboard**: OIDC (government IdP or enterprise SSO), JWT to gateway
- **Partner integrations**: mTLS plus scoped service accounts for media and banks

## Rate limits (default)

| Tier | Verify POST | Search GET |
|------|-------------|------------|
| Anonymous | 30 / hour / IP | 120 / hour |
| Registered citizen | 100 / hour | 300 / hour |
| Partner | Configured per contract | Higher |

429 responses include `Retry-After`. Limits are enforced in `api-gateway` with Redis token buckets.

## Idempotency

`POST /verify` accepts `Idempotency-Key` header; duplicate submissions return the same `caseId` within 24 hours.

## Webhooks

Partners may register HTTPS webhooks for `verdict.published` and `alert.viral_spike`. Payloads are signed (HMAC-SHA256).

## Internal service APIs

Java services communicate over mTLS inside the mesh. Python AI services expose `/v1/analyze` endpoints documented in each service `README` under `ai/`.

## Error model

```json
{
  "error": "rate_limited",
  "message": "Too many verification requests",
  "requestId": "01J..."
}
```

Never return raw stack traces to public clients.
