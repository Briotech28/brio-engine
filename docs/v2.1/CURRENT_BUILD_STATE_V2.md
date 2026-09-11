# CURRENT_BUILD_STATE_V2
Version 2.1-RC1 | Prepared 2026-09-10 | Based on historical evidence, not a live inspection today.

## Source precedence
Current verifiable production evidence > historical acceptance checkpoint > operator report. Latest approved design amendments govern future architecture. Official public documentation is not actual account entitlement. This file does not change production.

## Preserved historical verification (7 September 2026)
Phase 0 cloud foundation PASS. Project BRIO-SOCIAL-ENGINE-PROD; node BRIO-CONTROL-01; NYC1; Ubuntu 24.04; 1 vCPU/2 GB/50 GB. brioadmin has sudo; root and password SSH disabled; Docker administration intentionally requires sudo. API health/ready, PostgreSQL and service/timer reboot recovery passed. Original empty-state migration created 9 public tables. Encrypted backup upload and isolated restore passed.

Restream existing app BRIO ARCHIVIST passed OAuth state/code exchange and protected stream.read/storage.read endpoint tests, with ten history events reported. /etc/brio/restream-oauth.json passed root-owned 0600 storage validation. Missing scope metadata did not prevent real endpoint proof. This is not proof of today's access token, concurrent refresh, revocation handling or Test 002 discovery.

## Actual paths / identifiers (internal, non-secret)
- Repository: /home/brioadmin/brio-engine. Historical branch main; commits 43ae041,3eac3ff,4ae1bdd. CurrentHEAD/remotes/dirty state unknown.
- Migration: migrations/0001_phase0_core.sql. Current deployed schema must be inspected, not inferred from the conceptual V2 dictionary.
- Database/container: brio / brio-postgres, PostgreSQL 16 family; persisted volume; no public host database port.
- API: brio-api; localhost 127.0.0.1:8000; health and ready endpoints. Do not expose it for convenience.
- Protected general config: /etc/brio/secrets.env. Never print contents.
- B2 bucket: brio-media-master-4826.
- Backup remote/key: brio-backup: / brio-backup-writer; /root/.config/rclone/rclone.conf; prefix Brio/SHARED/BACKUPS/POSTGRES/.
- Backup script: /usr/local/sbin/brio-postgres-backup; nightly timer 09:15 UTC.
- Restore test: /usr/local/sbin/brio-postgres-restore-test; monthly day 1 at 10:00 UTC.
- Encryption key: /etc/brio/backup-encryption.key. Off-node recovery unproven. Initial AES-256-CBC/PBKDF2 implementation must not be described as authenticated encryption.
- Restream auth: /etc/brio/restream-oauth.json. Historical loopback callback http://127.0.0.1:8765/restream/callback, not customer production callback.
- Archivist intended config: /etc/brio/rclone-archivist.conf; remote brio-archivist:; key name brio-archivist-write; prefix Brio/CREATORS/BRIO-CR-001/.

## Interrupted / unknown
B2 Archivist key was created and saved by operator. Server installer lost SSH while waiting for hidden credential input; no acceptance output followed. Do not declare config absent, present, valid or compromised without a safe inspection. No key recreation until demonstrated need.

Archive Test 001 has not passed; Test 002 current availability unknown. No proof of transfer, manifest, DB provenance or second-run idempotency. If expired, retain historical fixture identity and approve a replacement test explicitly.

Private populated Git remote, GitHub connection, Codex workspace/agents, CI, deploy helper, portal, publisher, analytics, billing and100-creator operation are unproven. Pro upgrade/desktop update are operator-reported. No account/connector installation occurred while authoring this Binder.

## Risks / pending remediation
Temporary wider SSH source allowance was proposed during mobile-IP failures; deployed current firewall unknown. Network/path troubleshooting must distinguish IPv4 and IPv6 and normal Droplet Console from Recovery Console. Do not broaden permissions because one probe failed. Prior exposed passphrases are not reproduced; complete an authorized credential-risk review before external customer service. Do not falsely report password/key rotation as completed.

Retention automation, off-node backup-key recovery, infrastructure/systemd template capture, full-data recovery and safe private remote remain gates. Signed URLs/secrets must not appear in diagnostics. No new public port or root agent required. B2 Read/Write UI may include delete; inspect exact capabilities rather than assume least privilege.

## Exact next actions
B00-STATE-CAPTURE through an authorized access path: inspect current repo/schema and protected-config presence/owner/mode without content. Distinguish sudo failure from absence. Collect sanitized report. Reconcile B2 config, prove scoped list/write/read/digest without touching backup remote, then P1-ARCHIVIST and Archive Test 001. Parallel sandbox/UI/billing-test code can proceed against frozen contracts but cannot pass live gates without evidence.

## Session checkpoint fields
Date/time; repo commit; observed resources; operations actually executed; test IDs and result; sanitized evidence refs; created/revoked credential NAMES ONLY; changed files/services; unresolved risks; next packet/action. Record UNKNOWN explicitly rather than rely on vague memory.


## V2.1 language/privacy requirements — 10 September 2026
This revision is specification-only. Preserve all historical build evidence; no additional provider, schema, Codex repository connection or live runtime acceptance is established. Read LOCALIZATION_ARCHITECTURE.md, D2D_PRIVACY_CLARIFICATION.md, LOCALIZATION_PRIVACY_API_CONTRACTS.json and the added backlog before implementing affected files.

Canonical Story/Episode/creator identity stays unchanged across languages. Source/audio/subtitle/metadata locale and account route are explicit, versioned and owned. Unknown locale/destination does not silently fall back. English-source plus reviewed Spanish metadata/subtitles is the proposed first language pilot, not an account setup. Dubbing, voice cloning, lip-sync and translated-live have separate permission/quality gates. Do not clone customer voices automatically.

Faces: OFF-by-default obscuring; only requested or documented case-specific treatment. Customer identifiers: REDACT_FOR_PUBLICATION default; ordinary-info exceptions need subject authority/evidence, specific spans, source revision, locale/account/purpose/time and permission checks. Passwords, tokens, security answers, payment/bank credentials and customer account numbers cannot be included through an exception. Rescan translations, audio, captions, visual text and previews; never reconstruct removed values.

The package contains 282 specified acceptance cases, all NOT_RUN, and separate reference-unit/arithmetic checks. Do not convert the latter into a production PASS. B00-STATE-CAPTURE then B2 reconciliation and Archive Test 001 remain the next live sequence.
