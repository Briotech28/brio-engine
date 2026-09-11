# BRIO engineering instructions

Read docs/v2.1/README.md, CURRENT_IMPLEMENTATION_BASELINE.md and
IMPLEMENTATION_SEQUENCE.md before new work. The V2.1 contracts describe targets,
not deployed capabilities. Preserve historical Phase-0 PASS without claiming
current production health. Preserve Phase 0; do not rebuild the application.

- PostgreSQL is canonical structured truth; B2 is the binary media/IP lake.
  Restream is source ingest. Production must not depend on an operator's PC.
- Use additive migrations only. Never modify applied migrations, existing
  creator labels, legacy B2 paths or the working backup configuration/key.
  Inspect actual schema before mapping target contracts; use one migration owner.
- All new records, jobs, storage paths and access checks must enforce tenant and
  creator ownership. Existing foreign keys do not establish multi-tenant security.
- Require exact-version publication authorization, including media/text digests,
  source revision, privacy/rights versions, locale and actual destination account.
  Material changes invalidate approval; recheck authority at dispatch.
- Avoid capturing customer identifiers. Remove or mute customer names,
  residential addresses, phone/email, account/payment/authentication information
  from public output by default, across audio, pixels, captions and metadata.
  Face obscuring is OFF by default; targeted blur/masking requires a specific
  request or documented privacy/rights decision. Ordinary identifying information
  may have an explicitly authorized, evidenced, exact-scope exception. Secrets,
  authentication credentials and customer account numbers are never exceptions.
  Uncertainty holds for review. See D2D_PRIVACY_CLARIFICATION.md in docs/v2.1.
- Localization is first-class: one canonical Story/Asset lineage and creator
  identity; metadata, subtitles and optional authorized dubbing are derivative
  renditions. Language-specific accounts route independently and explicitly.
  Never create a creator identity per language or silently fall back to another
  locale/account. Creator voice permission never authorizes customer cloning.
  Translate protected release inputs; never reconstruct redacted values.
  Read docs/v2.1/LOCALIZATION_ARCHITECTURE.md before affected implementation.
- Deterministic code owns side effects. Use durable, idempotent jobs with bounded
  retries, leases, deduplication and reconciliation; model output is not authority.
- Never place secrets in Git, prompts or logs, including signed URLs and expanded
  environments. Diagnostics use sanitized references, never private values.
- Production changes require explicit approval. Deployment, public posting,
  charges, credential/network changes, deletion and private training require
  their applicable scope. Local test success never grants production authority.
- Follow BUILD -> TEST -> VERIFY -> RECORD: bounded patches, offline fixtures,
  reviewed diffs, actual test evidence and explicit unknowns. Archive Test 001
  remains the first live media gate. Parallel work must preserve its interfaces
  and cannot replace its acceptance. No unnecessary services or architecture.

For B01, stop after the reviewed local diff and tests: no commit, push or deploy.
