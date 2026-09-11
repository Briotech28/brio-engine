# BRIO V2.1 — Localization implementation brief

Normative target companion; use with the synchronized Binder and shared contracts. No runtime deployed.

## 91. MULTILINGUAL LOCALIZATION AND LANGUAGE DISTRIBUTION

### 91.1 Product objective and invariants
One authentic experience or approved fictional/educational treatment may reach different language audiences without creating a different historical truth, creator identity or tenant. Localization is a first-class logical module within BRIO, not a separate mandatory service, database, content universe or creator account. A single Story ID and, where relevant, Episode ID anchors every localized script, subtitle, dub, cover, render and publication. The original-language source remains authoritative; a translation never overwrites it.

The module accepts Volume I footage derived from an archived livestream or any other supported source, and Volume II scripts, scenes, episodes and series. It supports creators whose original language is not English and sources that mix languages. The first pilot is English source with a reviewed Spanish metadata/subtitle derivative; es-MX is the proposed target locale for that pilot, requiring creator confirmation rather than inferring that every Spanish-speaking audience is Mexican.

Core invariants: same owner and Story lineage; explicit source and target languages; protected release inputs; independently reviewable locale revisions; permitted voice use for every speaker; explicit destination-account routing; scoped costs; and publication only under the appropriate final authorization. Localization does not expand a rights grant, permit publication of redacted information or create an entitlement to additional posts.

### 91.2 Capability levels and rollout
| Level | Delivered capability | Default rollout and gate |
|---|---|---|
| L0 METADATA | Translated/localized title, description, cover text and permitted tags/CTA. Original media/audio unchanged. | First extension after original publishing contracts; truthful text, approved destination and exact revision review. |
| L1 SUBTITLES | Translated SRT/VTT and optional burned captions; original-language audio remains. | First live localization pilot. A subtitle derivative is not advertised as spoken-language dubbing. |
| L2 DUB | Reviewed translated dialogue rendered as target-language audio plus aligned captions/metadata. | After L1 acceptance, speaker-specific voice authorization, audio quality and provider-account proof. |
| L3 LIP_SYNC_OR_NATIVE_SCENE | Optional lip synchronization or locale-specific generated shot/scene production. | Separately authorized visual transformation, rights/disclosure, continuity, budget and final-media tests. Off by default. |
| LIVE_LOCALIZED | A delayed or realtime translated program feeding an authorized live destination. | Separate LIVE-LOC qualification; not implied by transcription, TTS streaming, Restream multistreaming or L1/L2 file workflows. |

All five levels are specified here. Feature flags keep unqualified functions unavailable rather than pretending an unsupported provider action succeeded. Deferring live activation does not delete its contract. Archive Test 001, three-stream ingest, privacy, final approval and account routing remain release gates.

### 91.3 Canonical language identity
Use validated BCP 47 language tags for content locales, such as en-US, es-MX, es-419, pt-BR, fr-FR, de-DE, ja or ar. Store source_language, source_locale when known, and per-segment language for code-switching. An unknown language remains und/UNKNOWN; mixed-language content can use mul with segment-level tags. Do not guess a region from a voice, customer address or interface language. Provider language codes are mapped in a versioned adapter table; code acceptance does not prove a particular accent is available. [W42]

Separate audio_locale, subtitle_locale, metadata_locale, target_market and portal_ui_locale. A creator may use an English portal, record English audio, publish Spanish subtitles to a U.S. audience, and keep USD offers. These are independent fields. Region tags describe language variants, not rights to sell a product in that region or guaranteed geographic delivery.

Normalize Unicode and canonical tag casing for keys without discarding the original submitted/display tag. Validate provider and platform supported tags before scheduling work. Explicit fallback, for example es-MX -> es, requires creator-approved policy and disclosure of any lost dialect promise. Never silently substitute another language or destination account.

### 91.4 Asset and series relationships
A localization_set binds a canonical story and source editorial revision to its localized_renditions. A rendition has its own immutable text/media revisions while retaining canonical_story_id, original_asset_id, source_revision_id, source transcript/script revision and source time-map version. Existing assets remain valid; locale fields are additive, and historical unknown locales are not automatically backfilled as en-US.

Example labels, not actual existing objects:

```text
BRIO-STORY-001 / creator BRIO-CR-001
  original asset revision / source language en-US
  es-MX rendition / English audio + Spanish captions
  pt-BR rendition / licensed Portuguese dub
  fr-FR rendition / localized AI episode from same Episode ID
  de-DE rendition / metadata-only, when approved
```

Series localization uses the same series and episode sequence with locale-specific title, description, pronunciation, voice casting, CTA and publication routes. Keep narrative facts, historical period and character identity stable. Source scripts and translated scripts remain side by side. A market-specific educational example is a disclosed adaptation, not a fabricated historical customer interaction.

For Volume II, reuse accepted visual shots where composition, rights, text and timing permit. Re-render only changed on-screen text, speech-dependent shots, lip-sync or locale-specific framing. A different language does not require regenerating all visuals or retraining a creator model. Keep clean video plus dialogue/music/effects stems when available to avoid repeated lossy renders.

### 91.5 Selected implementation and vendor boundaries
The initial automation path is the planned BRIO text-model adapter for structured translation of reviewed text, followed by FFmpeg for captions and assembly. The exact model is selected against locale fixtures, privacy terms and cost, not hardcoded by this document. A machine-learning provider supplies language conversion; FFmpeg supplies deterministic subtitle/audio rendering and must be built with required filters/font support. [W43]

Restream's current recording transcription documentation specifies 36 supported languages and a paid-plan requirement. Its Clips UI can create translated captions. These are separate capabilities; neither page proves a public translation API or automatic live speech translation. Retain the existing Restream source-transcript API where eligible; do not automate browser clicks as the large-scale media backbone. [W44-W45]

Descript documents translation/dubbing workflows and is a supervised editorial adapter. Its feature announcement distinguishes caption-only regional options from spoken dialect support. BRIO must verify the specific account, export, editing and API route before relying on unattended dubbing or a regional accent. A desktop feature is not a production API contract. [W46-W47]

For a controllable L2 first implementation, generate audio from approved translated text using an eligible licensed stock voice or explicitly authorized creator voice, then assemble it deterministically. This separates translation, voice identity and timing review. OpenAI's speech endpoint documents multilingual TTS and disclosure of synthetic voice use. Its completed-file audio translation endpoint is an into-English workflow, not an English-to-Spanish caption engine; do not wire that endpoint to arbitrary target locales. [W48-W49]

ElevenLabs Dubbing is an optional candidate, not a purchased or connected dependency. Its currently documented v2 behavior automatically clones original speakers. Therefore a multi-speaker customer interaction cannot be sent to that workflow merely because the creator authorized their own voice. Bring-your-own translation/transcript and edit/regenerate capabilities also have enterprise restrictions. Select another approved workflow when exact script control or per-speaker rights cannot be enforced. [W50-W51]

The localization capability registry records, separately: documented feature, API availability, BRIO account entitlement, source/target locale pair, speech dialect, output formats, script-control level, speaker cloning behavior, retention, quotas, price unit, last verification, fixture result and fallback. No language-count marketing claim becomes a promise that every language, dialect and workflow is qualified.

### 91.6 Production pipeline for archived real media
1. Select an eligible canonical story/edit based on quality, audience evidence and creator language preferences. Do not translate every hour of every stream by default.
2. Freeze the source editorial revision and its source-time map. Resolve material transcript errors and factual claims before translation.
3. Run the source Privacy Map. Build a release-scoped sanitized text package, with linked redaction markers and only explicitly valid privacy exceptions. For media-to-media providers, prepare a correspondingly protected audio/video input. Private originals remain access-controlled evidence, not default vendor inputs.
4. Reserve translation/voice/render budget and deduplicate the exact rendition intent. Resolve glossary, series style, permitted CTA and speaker rights versions.
5. Translate by aligned utterance groups with sufficient context. Preserve quantities, negation, uncertainty, speaker attribution, pricing/currency, service geography and historical outcomes. Never turn 'scheduled' into 'installed', translate a fiber price into an unverified local offer or replace a censored customer name with an inferred one.
6. Validate output structure, missing/extra segments, protected placeholders, terminology, potential PII and claims. Route low-confidence or consequential discrepancies to locale-qualified review.
7. Build subtitles and/or dub using the rendition's output clock. Keep separate source and translated cue boundaries. Render only the selected approved outputs from the authorized high-quality source.
8. Run target-language text, media, privacy and technical QC. Final evaluation checks audio, captions, covers, descriptions, on-screen text and all delivered tracks, not just the model response.
9. Present each locale's finished preview and exact destinations for final authorization. A Spanish text approval is not approval of a later synthesized Spanish voice track.
10. Dispatch through the common publisher/governor. Record each external result, reconcile failures, finalize actual usage and update locale-aware analytics. Successful original-language work need not wait for a failed French rendition unless an explicitly approved coordinated-launch policy requires it.

[[FIGURE:localization]]

### 91.7 Translation quality, editorial intent and review
A translation preserves factual meaning while making idioms and references comprehensible. It may localize register, punctuation, readable line breaks and explanatory context. It must not invent familiarity, professional expertise, customer outcomes, money amounts, relationship claims or market availability. Keep translated dialogue distinguishable from archival verbatim speech. Synthetic dubbing does not prove that the creator personally speaks the target language.

Maintain a creator-private, locale-pair translation glossary with approved terms, do-not-translate entries, pronunciation, tone, forbidden phrasings and versioned corrections. A customer name is not a glossary entry merely because it appears in a transcript. Generic approved brand terms may be shared; private examples and identity-specific language remain scoped. A creator's localized series style is Adaptive Expression, not a new Canon or universe.

Store quality evidence as structured dimensions: semantic fidelity, omissions/additions, terminology, numbers/claims, subtitle readability, speaker mapping, privacy and target-language fluency. translation_confidence is nullable and accompanied by method/calibration. A model's self-score or back-translation is a diagnostic, not proof of accuracy. At first locale launch, require qualified human review for the pilot and all high-risk claims or privacy exceptions. Routine automation is permitted only after a documented evaluation and enrolled policy; unknown quality stays HOLD.

Reviewers are explicitly authorized for the relevant creator and locales. Payment access, administrator status or a claim of fluency does not silently grant publishing rights. Separate translation review from final publication authorization where roles differ. Keep source/target previews and reasons so the creator can request changes without replacing canonical facts.

### 91.8 Subtitles, scripts, timing and fonts
Produce UTF-8 SRT/VTT sidecars as permitted, plus optionally styled burn-ins. Regroup long translations rather than compressing readable text into impossible cue durations. Language-specific reading-speed and line-length profiles are evaluated; no universal Latin-character limit is asserted for every writing system. RTL shaping, bidirectional numbers, Arabic joining, CJK wrapping, combining marks and fallback glyphs require fixture tests. The deployment references licensed font packages and font hashes; this engineering release does not distribute font files. [W43]

Preserve source_start_ms/source_end_ms and target_start_ms/target_end_ms through normalization, cuts and retiming. Subtitle cues for the original audio and for a longer dub are different artifacts. A dub tied to a native extra audio track must fit the existing video's timeline; if it cannot, recut a separate approved rendition rather than mislabeling an unsynchronized track.

Do not layer target captions over an English burned-caption master. Use the clean, privacy-protected master and apply only the approved target design. Clean means without optional branding/captions, not without required redactions. Do not reveal previously hidden names through translation of lower-thirds, metadata, thumbnails or opening/closing cards.

### 91.9 Dubbing and per-speaker rights
voice_mode is ORIGINAL_AUDIO, STOCK_TRANSLATION_VOICE, AUTHORIZED_CREATOR_VOICE or AUTHORIZED_PARTICIPANT_VOICE. Each generated speaker uses a recorded rights grant, voice provider/profile, locale support, script revision and performance result. Seeing a face or recording a voice does not authorize cloning it. Customer speakers default to original audio with subtitles, or licensed non-imitative translation voices under a disclosed approved dub. Do not automatically retain an unredacted original under a quieter dubbed mix.

L2 assembly may preserve licensed music/room sound while replacing dialogue. Inspect all stems and channels for private speech bleed. Caption text should follow the final spoken translation, with the protected meaning and required omissions intact. Initial technical checks include no unexpected truncation/overlap, intelligibility, absence of clipping, calibrated sync, voice consistency and honest provenance. Minor time stretching is subject to quality limits; excessive rate distortion requires shorter approved phrasing or a separate edit, not an inaudible high-speed dub.

L3 lip sync is an additional visual transformation, not automatically part of translation. Default OFF. Require specific authorization, faithful translated meaning, disclosure as applicable and reapproval of the altered video. Ordinary translation should not change a customer's expression, face, emotion or actions. Preserve source footage and any rights/restrictions on generated use.

### 91.10 Language-specific account routing and publication identity
Each connected social account remains an explicitly owned OAuth-authorized destination. Add locale routes, not separate creators for each language. A route binds tenant, creator, channel/series purpose, allowed content locales, target market, actual social_account_id, format, distribution mode and version. A user-visible label such as 'BRIO Espanol' is not account identity. Handle changes do not silently change immutable platform account ownership.

Support two strategies, selected per channel and capability:

| Strategy | When useful | Required control |
|---|---|---|
| SAME_POST_TRACKS | The platform exposes an eligible language/audio/caption/metadata feature on one external video. | One base publication, separately versioned publication_components, qualified update/removal route and no duplicated base analytics. |
| SEPARATE_ACCOUNT_RENDITION | Dedicated locale accounts have a coherent audience strategy, rights and operating capacity. | New publication per authorized account/occurrence, exact locale mapping, separate quota and feedback/analytics. |

YouTube documents multi-language audio on a video or Short for eligible creators and describes Studio-based upload, while its Data API documents caption insertion and localized video metadata. Those do not collectively prove an automated public endpoint for uploading every audio-track type. Record native manual action for unproven routes. Default recommendation: use eligible same-post language features for long-form when practical; use dedicated locale accounts where the creator's actual audience strategy warrants them. [W52-W54]

For TikTok, Instagram, X and other adapters, use an explicitly rendered target-language file when native tracks are unsupported/unverified, and apply current consent, account, quota and disclosure rules. Do not treat Restream's ability to send one feed to several accounts as generating distinct language feeds. Do not create accounts or share logins automatically. Each new language-account connection is a controlled authorization action.

The publisher uniqueness invariant remains one canonical distribution occurrence per actual external account and creative occurrence. Locale revisions/components enrich that intent; a model retry or change of translation provider must not accidentally generate a fresh publication occurrence. Different planned target-language posts need distinct approved occurrence IDs. Simultaneous language versions on the same account require audience/cadence review rather than bypassing duplicate detection because text changed language.

### 91.11 Authorization, changes and removals across languages
The revision fingerprint extends section 81 with target audio/subtitle/metadata locales, localization level, source revision digest, translated script/text digest, subtitle/dub/cover references, privacy policy and exception versions, voice rights, route version and exact destination. Existing final approvals authorize the original only unless they explicitly include listed locale revisions. Batch review displays individual locale results; an error does not silently approve the rest.

Source correction or revocation marks dependent translations STALE and invalidates affected pending authorization through an outbox-driven dependency walk. Changes in material translation, privacy exception, voice, locale, disclosure or destination require reapproval. Harmless logging metadata does not. Before dispatch, recheck the current policy/rights epoch even if a background invalidation job is delayed.

For already published content, initiate the appropriate correction/removal assessment; never claim that updating a local subtitle file changes every platform copy. A creator can remove one locale rendition, all versions of one story, or a specific audio/caption component when the adapter supports it. Preview the affected posts/components and obtain scoped confirmation. Deleting a shared base video can remove all its language tracks, so the interface must show that consequence. Component-only removal does not erase the canonical Story or other accounts' posts.

Native automatic translation/dubbing is also a governed publisher setting. Record whether a platform may generate or replace languages independently. Disable or require review of native auto-dubs for strict exact-version channels when available; otherwise disclose the residual limit and do not advertise controlled-track fidelity. Discover external edits when supported. Customer deletion and rights revocation traverse localized assets, caches, transcripts, datasets and provider jobs as well as originals.

### 91.12 Creator Portal and My AI integration
Add a Languages section within existing creator settings and a locale tab group inside each Story/review card. Show original language, target languages, capability levels, reviewer requirements, voice choice, destinations and estimated usage before fan-out. The portal language is an independent accessibility setting. Supported choices reflect actual configured providers; unsupported options are not selectable as working features.

Review shows original context and target preview side by side, with separate controls for subtitle wording, pronunciation, culturally appropriate phrasing, cover/text, audio and routes. Creators may approve one language, request changes on another, pause a locale route or remove selected published versions. Show HOLD, STALE, ACTION_REQUIRED and missing fluent-reviewer states clearly.

Feedback scope is this rendition, this series+locale, this creator+locale, or an approved broader preference. A Spanish wording correction must not rewrite the English source transcript or every creator's voice policy. Promotion to translation memory is reviewed and versioned. Changing a privacy decision in one locale must not leak identifying text into shared memory. Multi-tenant authorization from section 80 applies to reviewers, comparisons, downloads and training inputs.

### 91.13 Live versus post-live localization
The immediate path is POST_LIVE: archive a completed recording, select a story, localize and publish later. This works with the existing Archivist and does not translate what viewers already heard on a live broadcast. PRE_RECORDED_LOCALIZED_PLAYOUT is a separate mode: a previously approved localized video can be streamed as prerecorded programming where supported; it must not be represented as a spontaneous current event.

LIVE_DELAYED and LIVE_REALTIME require a separate live-session contract. A candidate public provider now documents streaming speech-to-speech translation with audio and transcript outputs. Its existence demonstrates a possible component, not a complete BRIO video broadcast, D2D privacy filter or approved destination integration. Provider/access, language, voice behavior, latency, data use and costs must be qualified. [W55-W56]

The selected safe architecture for privacy-sensitive live translation is: private ingest -> synchronized bounded audio/video delay -> ASR/turn finalization -> privacy policy -> translated approved release turn -> authorized TTS/audio -> A/V alignment -> per-locale encoder -> approved live endpoint. Persist original authorized private input and each emitted language track with clock mappings. Maintain a neutral holding slate and silence when a turn is unresolved or the redaction buffer cannot keep up. Never fall back to raw unredacted audio on translation failure.

Direct source-conditioned realtime speech translation may be used only where the input is already approved/sanitized and voice rights permit it; it is not the default processor for unscripted customers giving account data. Even a delayed detector cannot promise perfect live privacy. For high-risk D2D data entry, mute/stop capture or keep the session private and publish reviewed derivatives later.

A live_session_localization plan binds approved destinations, source and target locales, provider profile, voice rights, delay budget, max sessions/cost, fallback, moderation authority, clock and recording policy. Initial pilot delay target of 15-30 seconds is a test hypothesis, not a promise; latency distributions and safe release must be measured on actual footage. If sufficient privacy review requires more time, increase delay or use post-production. Video quality profiles and destination support remain independent of audio translation.

Run fan-out as separate locale feeds, or explicit platform-supported tracks only after qualification. One locale failure can pause that locale without corrupting the others; a source/privacy incident pauses all affected outputs. Resume requires a current policy snapshot. An emitted segment is not recalled by canceling a queue. Report LIVE-LOC=NOT_QUALIFIED until end-to-end tests cover disconnects, rate limits, partial turns, code-switching, audio drift, privacy failure and emergency stop.

### 91.14 Localization analytics and growth discipline
Track each rendition and publication independently by source story, locale, market, account, platform, format, age, audio/subtitle mode, route and production revision. Same-post audio/caption components share a base external publication; do not sum its total views once per language. Where the platform exposes language-level metrics through an authorized path, record them separately with denominator and source. If only Studio exposes them, label manual import; API availability is not inferred. Missing language-level metrics remain UNAVAILABLE. [W52]

Compare localized stories with appropriate account and locale baselines, controlling for publishing age, distribution budget, timing, dubbing mode and account maturity. Language markets are not randomized treatments by default; observed differences do not establish translation caused growth. Record commercial availability and qualified-lead destination, not merely translated view counts. Cross-owner aggregation continues to obey section 44 and platform data-use rules.

Pilot one or two target languages with a repeatable cadence and qualified editorial review before expanding broadly. Select languages from existing audience evidence and business fit; do not create 100 accounts because a provider lists 100 languages. Track accepted-rendition rate, revision burden, meaning/PII failures, turnaround, returning audience where available, qualified conversion and incremental cost per accepted locale minute. Community replies and customer service in target languages need explicit coverage; translation does not automatically create staffing or product-service availability.

### 91.15 Metering and commercial boundaries
Original source ingestion is billed once according to the existing plan. Translation text usage, subtitle target-minutes, dubbed target-minutes, optional lip-sync/render work, additional stored bytes and platform publications are distinct units. One 60-second clip translated to three target languages consumes three target-minutes for the selected operation; it is not three new source minutes. A same-post caption/audio component does not consume a new base publication, but incurs its documented API/component/update cost. A separately published locale video does consume a publication instance.

Reserve budget for the selected candidate set and locale fan-out, finalize actual successful usage, release canceled reservations and deduplicate retries. Correcting a BRIO defect does not charge the creator twice; its real provider costs still remain in the internal cost ledger. A creator-requested substantive rewrite follows the disclosed revision allowance. Newly requested localization has a cost preview and explicit entitlement/overage policy; no unlimited dubbing is assumed inside existing $249/$599/$1,299 hypotheses.

Use package-level language allowances or metered add-ons after a measured pilot, with quoted units and no hidden automatic spend. Dubbing providers can be substantially more expensive than text/subtitle localization. W50 publishes a starting per-source-minute dubbing price; expanded rights, editing access, plan minima and actual multilingual billing require account verification. Appendix L and modeling/localization_economics.py separate core fees from added localization expense and do not count unapproved add-on revenue.

At 100 Growth creators with 60 original one-minute clips each, selecting half for two additional subtitle languages yields 6,000 localized one-minute renditions. Four separate destination posts per rendition add 24,000 publications to the original 24,000. Adding native captions to an existing post instead changes component/API load, not base post count. This arithmetic is a workload scenario, not an assertion that platform quotas or user entitlements permit it. Source storage is not multiplied; derivative and delivery storage are.

### 91.16 Schema, API and event contracts
Appendix H extends existing source, asset, revision, rights, publication, usage and analytics records and adds localization_profiles, translation_glossaries, localization_sets, localized_renditions, translation_segments, media_language_tracks, locale_account_routes, publication_components and live_localization_sessions. The target schema remains descriptive until reconciled to actual migrations.

The API exposes scoped plan/estimate, rendition creation, review, route management and component/removal commands (Appendix I). GET only retrieves state; it never incurs a translation charge or grants permission. An estimate has a digest/expiry and server-priced units. A production request references that estimate and the frozen source/policy versions, with an idempotency key. Duplicate provider callbacks are stored/reconciled once. Tokens and full signed URLs are not returned in ordinary job payloads or logs.

Job types: PLAN_LOCALIZATION, TRANSLATE_RENDITION, VALIDATE_TRANSLATION, RENDER_LOCALIZED_MEDIA, VERIFY_LOCALIZED_MEDIA, RECONCILE_PUBLICATION_COMPONENT and, only after activation, RUN_LIVE_LOCALIZATION. They use section 51 leases, fair scheduling, backpressure and terminal errors. Lifecycle: PLANNED -> INPUT_READY -> TRANSLATING -> REVIEW_REQUIRED -> TEXT_APPROVED -> RENDERING -> QC_REQUIRED -> READY_FOR_AUTHORIZATION; exceptional states HOLD, STALE, FAILED, CANCELED. This lifecycle never replaces publication/approval states or grants publication implicitly.

### 91.17 Build packets and acceptance
LOCALIZATION-CONTRACTS can run after B01 and frozen ownership/version contracts, parallel to Archivist. LOCALIZATION-L1 depends on usable transcripts, privacy policy, rendering and publication interfaces; live activation waits for those existing gates. LOCALIZATION-L2 adds speaker rights and exact-script audio quality. LOCALIZATION-SERIES integrates L1/L2 with Volume II. LIVE-LOC is an optional separately approved capability, not a blocker for the first media loop.

L1 pilot exit: one canonical story yields its original plus a reviewed es-MX metadata/subtitle version; all protected customer information remains excluded; both map to approved destinations; repeated jobs do not duplicate outputs/usage/posts; source correction invalidates dependent approval; final HD quality is maintained. L2 adds voice rights per speaker, intelligibility/sync, pronunciation, translated meaning, signed provenance and independent final review. Series exit checks reused visual lineage and a locale script/episode without false historical language claims.

Use LOC-001 onward and the linked PRIV cases in Appendix K. All provider/media/production cases remain NOT_RUN in this release. Reference policy tests in the package illustrate selected invariants with synthetic data; they do not certify actual translation, media redaction, public posting or live throughput.

