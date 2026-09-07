BEGIN;

CREATE EXTENSION IF NOT EXISTS pgcrypto;

-- ============================================================
-- BRIO Social Growth Engine
-- Migration 0001: Phase 0 Core Database
-- ============================================================

-- 1. TENANTS
CREATE TABLE IF NOT EXISTS tenants (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    tenant_code TEXT NOT NULL UNIQUE,
    name TEXT NOT NULL,
    status TEXT NOT NULL DEFAULT 'ACTIVE',
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    settings_json JSONB NOT NULL DEFAULT '{}'::jsonb
);

-- 2. CREATORS
CREATE TABLE IF NOT EXISTS creators (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    tenant_id UUID NOT NULL REFERENCES tenants(id) ON DELETE RESTRICT,
    creator_code TEXT NOT NULL UNIQUE,
    public_name TEXT NOT NULL,
    status TEXT NOT NULL DEFAULT 'ACTIVE',
    participation_model TEXT NOT NULL DEFAULT 'CORE',
    canon_current_version INTEGER NOT NULL DEFAULT 1,
    approval_mode TEXT NOT NULL DEFAULT 'MANUAL',
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE INDEX IF NOT EXISTS idx_creators_tenant_id
    ON creators(tenant_id);

-- 3. SOCIAL ACCOUNTS
CREATE TABLE IF NOT EXISTS social_accounts (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    creator_id UUID NOT NULL REFERENCES creators(id) ON DELETE RESTRICT,
    platform TEXT NOT NULL,
    handle TEXT,
    owner_type TEXT,
    adapter TEXT,
    external_account_id TEXT,
    auth_ref TEXT,
    scopes_json JSONB NOT NULL DEFAULT '[]'::jsonb,
    health_state TEXT NOT NULL DEFAULT 'UNKNOWN',
    token_expiry TIMESTAMPTZ,
    last_checked_at TIMESTAMPTZ,
    UNIQUE (creator_id, platform, external_account_id)
);

CREATE INDEX IF NOT EXISTS idx_social_accounts_creator_id
    ON social_accounts(creator_id);

-- 4. STREAMS
CREATE TABLE IF NOT EXISTS streams (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    creator_id UUID NOT NULL REFERENCES creators(id) ON DELETE RESTRICT,
    platform_source TEXT NOT NULL,
    restream_event_id TEXT,
    started_at TIMESTAMPTZ,
    ended_at TIMESTAMPTZ,
    duration_ms BIGINT,
    title TEXT,
    status TEXT NOT NULL DEFAULT 'DISCOVERED',
    UNIQUE (creator_id, restream_event_id)
);

CREATE INDEX IF NOT EXISTS idx_streams_creator_id
    ON streams(creator_id);

CREATE INDEX IF NOT EXISTS idx_streams_started_at
    ON streams(started_at);

-- 5. SOURCE ASSETS
CREATE TABLE IF NOT EXISTS source_assets (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    creator_id UUID NOT NULL REFERENCES creators(id) ON DELETE RESTRICT,
    stream_id UUID REFERENCES streams(id) ON DELETE SET NULL,
    origin_class TEXT NOT NULL,
    source_type TEXT NOT NULL,
    source_external_id TEXT,
    canonical_filename TEXT,
    b2_key TEXT,
    legacy_storage_path TEXT,
    byte_size BIGINT,
    duration_ms BIGINT,
    width INTEGER,
    height INTEGER,
    video_codec TEXT,
    audio_codec TEXT,
    sha256 TEXT,
    archive_state TEXT NOT NULL DEFAULT 'PENDING',
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    UNIQUE (creator_id, source_external_id)
);

CREATE INDEX IF NOT EXISTS idx_source_assets_creator_id
    ON source_assets(creator_id);

CREATE INDEX IF NOT EXISTS idx_source_assets_stream_id
    ON source_assets(stream_id);

CREATE INDEX IF NOT EXISTS idx_source_assets_archive_state
    ON source_assets(archive_state);

-- 6. JOBS / DURABLE QUEUE
CREATE TABLE IF NOT EXISTS jobs (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    tenant_id UUID NOT NULL REFERENCES tenants(id) ON DELETE RESTRICT,
    creator_id UUID REFERENCES creators(id) ON DELETE RESTRICT,
    job_type TEXT NOT NULL,
    status TEXT NOT NULL DEFAULT 'PENDING',
    payload_json JSONB NOT NULL DEFAULT '{}'::jsonb,
    priority INTEGER NOT NULL DEFAULT 100,
    attempt_count INTEGER NOT NULL DEFAULT 0,
    max_attempts INTEGER NOT NULL DEFAULT 5,
    available_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    locked_at TIMESTAMPTZ,
    locked_by TEXT,
    last_error TEXT,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    updated_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE INDEX IF NOT EXISTS idx_jobs_queue
    ON jobs(status, available_at, priority);

CREATE INDEX IF NOT EXISTS idx_jobs_creator_id
    ON jobs(creator_id);

-- 7. AUDIT EVENTS
CREATE TABLE IF NOT EXISTS audit_events (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    tenant_id UUID NOT NULL REFERENCES tenants(id) ON DELETE RESTRICT,
    creator_id UUID REFERENCES creators(id) ON DELETE RESTRICT,
    event_type TEXT NOT NULL,
    actor_type TEXT,
    actor_ref TEXT,
    entity_type TEXT,
    entity_ref TEXT,
    details_json JSONB NOT NULL DEFAULT '{}'::jsonb,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE INDEX IF NOT EXISTS idx_audit_events_tenant_created
    ON audit_events(tenant_id, created_at);

CREATE INDEX IF NOT EXISTS idx_audit_events_creator_created
    ON audit_events(creator_id, created_at);

-- 8. ARCHIVE MANIFESTS
CREATE TABLE IF NOT EXISTS archive_manifests (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    source_asset_id UUID NOT NULL UNIQUE
        REFERENCES source_assets(id) ON DELETE RESTRICT,
    restream_source_json JSONB NOT NULL DEFAULT '{}'::jsonb,
    b2_verification_json JSONB NOT NULL DEFAULT '{}'::jsonb,
    ffprobe_json JSONB NOT NULL DEFAULT '{}'::jsonb,
    verified_at TIMESTAMPTZ,
    manifest_b2_key TEXT
);

-- 9. COST LEDGER
CREATE TABLE IF NOT EXISTS cost_ledger (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    tenant_id UUID NOT NULL REFERENCES tenants(id) ON DELETE RESTRICT,
    creator_id UUID REFERENCES creators(id) ON DELETE RESTRICT,
    source_asset_id UUID REFERENCES source_assets(id) ON DELETE RESTRICT,
    job_id UUID REFERENCES jobs(id) ON DELETE RESTRICT,
    cost_category TEXT NOT NULL,
    provider TEXT,
    model TEXT,
    quantity NUMERIC(18,6),
    unit TEXT,
    amount_usd NUMERIC(18,6) NOT NULL DEFAULT 0,
    metadata_json JSONB NOT NULL DEFAULT '{}'::jsonb,
    incurred_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE INDEX IF NOT EXISTS idx_cost_ledger_tenant_incurred
    ON cost_ledger(tenant_id, incurred_at);

CREATE INDEX IF NOT EXISTS idx_cost_ledger_creator_incurred
    ON cost_ledger(creator_id, incurred_at);

-- ============================================================
-- PHASE 0 SEED DATA
-- ============================================================

INSERT INTO tenants (
    tenant_code,
    name,
    status
)
VALUES (
    'BRIO',
    'BRIO',
    'ACTIVE'
)
ON CONFLICT (tenant_code) DO NOTHING;

INSERT INTO creators (
    tenant_id,
    creator_code,
    public_name,
    status,
    participation_model,
    canon_current_version,
    approval_mode
)
SELECT
    id,
    'BRIO-CR-001',
    'BRIO',
    'ACTIVE',
    'CORE',
    1,
    'MANUAL'
FROM tenants
WHERE tenant_code = 'BRIO'
ON CONFLICT (creator_code) DO NOTHING;

COMMIT;
