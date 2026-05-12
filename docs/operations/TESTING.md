# Testing framework

## Layers

| Layer | Location | Tools |
|-------|----------|-------|
| Unit | `services/*/src/test`, `ai/*/tests` | JUnit 5, pytest |
| Contract | `tests/contract` | OpenAPI diff, Pact (roadmap) |
| Integration | `tests/integration` | Testcontainers (Postgres, Kafka, Redis) |
| E2E | `tests/e2e` | Playwright against portal + gateway |
| Load | `tests/load` | k6 scripts for verify and search SLOs |
| AI evaluation | `ai/evaluation` | Gold sets per language and verdict policy |

## Policy tests

Automated cases assert that breaking news without tier-0 sources never receives `verified_false` from automated-only paths.

## Security

- OWASP ZAP baseline in CI against staging
- Dependency scanning (Maven, npm, pip)

## Running locally

```bash
mvn -f services/pom.xml test
pytest ai/nlp-service/tests
npm test --prefix apps/portal
```

Integration suite requires Docker for Testcontainers.
