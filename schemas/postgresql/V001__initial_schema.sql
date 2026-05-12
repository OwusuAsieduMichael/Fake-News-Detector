-- Ghana Digital Trust Platform — initial PostgreSQL schema

CREATE EXTENSION IF NOT EXISTS "pgcrypto";

CREATE TABLE organizations (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    name TEXT NOT NULL,
    org_type TEXT NOT NULL,
    verification_tier SMALLINT NOT NULL DEFAULT 2,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE sources (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    organization_id UUID REFERENCES organizations(id),
    platform TEXT NOT NULL,
    external_id TEXT,
    domain TEXT,
    credibility_score NUMERIC(5, 4),
    metadata JSONB NOT NULL DEFAULT '{}'::jsonb,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE claim_cases (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    status TEXT NOT NULL DEFAULT 'open',
    sensitivity TEXT NOT NULL DEFAULT 'standard',
    language TEXT,
    submitted_via TEXT NOT NULL,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    published_at TIMESTAMPTZ
);

CREATE TABLE claims (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    case_id UUID NOT NULL REFERENCES claim_cases(id) ON DELETE CASCADE,
    normalized_text TEXT NOT NULL,
    claim_hash TEXT NOT NULL UNIQUE,
    entities JSONB NOT NULL DEFAULT '[]'::jsonb,
    patterns JSONB NOT NULL DEFAULT '{}'::jsonb,
    extracted_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE evidence_items (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    case_id UUID NOT NULL REFERENCES claim_cases(id) ON DELETE CASCADE,
    evidence_type TEXT NOT NULL,
    source_id UUID REFERENCES sources(id),
    url TEXT,
    storage_key TEXT,
    captured_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE verdicts (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    case_id UUID NOT NULL REFERENCES claim_cases(id) ON DELETE CASCADE,
    label TEXT NOT NULL,
    fake_probability NUMERIC(5, 4) NOT NULL,
    confidence NUMERIC(5, 4) NOT NULL,
    explanation_score NUMERIC(5, 4) NOT NULL,
    policy_version TEXT NOT NULL,
    model_bundle_version TEXT NOT NULL,
    is_automated BOOLEAN NOT NULL DEFAULT TRUE,
    published BOOLEAN NOT NULL DEFAULT FALSE,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE verdict_reasons (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    verdict_id UUID NOT NULL REFERENCES verdicts(id) ON DELETE CASCADE,
    code TEXT NOT NULL,
    summary TEXT NOT NULL,
    weight NUMERIC(5, 4) NOT NULL DEFAULT 0
);

CREATE TABLE review_tasks (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    case_id UUID NOT NULL REFERENCES claim_cases(id) ON DELETE CASCADE,
    priority SMALLINT NOT NULL DEFAULT 5,
    assigned_to UUID,
    decision TEXT,
    override_label TEXT,
    notes TEXT,
    decided_at TIMESTAMPTZ
);

CREATE TABLE audit_events (
    id BIGSERIAL PRIMARY KEY,
    actor_id UUID,
    actor_role TEXT NOT NULL,
    action TEXT NOT NULL,
    resource_type TEXT NOT NULL,
    resource_id UUID,
    payload JSONB NOT NULL DEFAULT '{}'::jsonb,
    ip_hash TEXT,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE INDEX idx_claim_cases_status ON claim_cases(status);
CREATE INDEX idx_claims_case_id ON claims(case_id);
CREATE INDEX idx_verdicts_case_id ON verdicts(case_id);
CREATE INDEX idx_audit_events_created_at ON audit_events(created_at);
