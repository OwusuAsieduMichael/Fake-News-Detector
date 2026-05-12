# Frontend architecture

## Applications

| App | Path | Audience |
|-----|------|----------|
| Public verification portal | `apps/portal` | Citizens, journalists |
| Analyst dashboard | `apps/analyst-dashboard` | Internal reviewers, supervisors |

Both use **Next.js** (App Router), **React**, TypeScript, and shared design tokens.

## Public portal

Routes:

- `/` — Submit link, text, screenshot, or video reference; explain five verdict labels
- `/search` — Claim search with filters (topic, label, date)
- `/cases/[id]` — Verdict detail, reasons, related fact-checks
- `/about/methodology` — Transparency on models and sources

UX rules:

- Default copy avoids “fake” for `unverified` and breaking stories
- Show confidence and explanation coverage, not only a single percentage
- WCAG 2.1 AA, low-bandwidth mode, English plus Twi toggle (content i18n roadmap)

Data fetching: React Server Components for SEO on case pages; client mutations via gateway BFF routes.

## Analyst dashboard

Routes:

- `/queue` — Prioritized review tasks
- `/cases/[id]` — Evidence timeline, model signals, override with mandatory notes
- `/investigations` — Audit-friendly investigation log export
- `/sources` — Credibility admin (read-only for junior analysts)

Role-based UI: `analyst`, `senior_analyst`, `supervisor`, `admin`. Overrides on election-tagged cases require `senior_analyst` or dual approval.

## Shared packages (future)

`packages/ui`, `packages/api-client` generated from OpenAPI for type-safe clients.

## Security

- CSP, HSTS, Subresource Integrity on static assets
- No PII in client analytics; consent banner for optional telemetry
- Dashboard behind VPN or Zero Trust in production
