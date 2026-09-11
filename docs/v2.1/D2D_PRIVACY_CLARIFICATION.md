# BRIO V2.1 — D2D privacy implementation policy

Supersedes the earlier launch-kit clarification. Faces remain visible by default. Confirmed customer identifiers are removed from public output by default; ordinary identifying information can be retained only through the approved exact-scope exception process below.

## 92. D2D PRIVACY DEFAULTS, REQUESTED FACE PROTECTION AND EXCEPTIONS

### 92.1 The definitive default
Preserve natural faces, expressions, gestures and interactions. FACE_OBSCURING_DEFAULT=OFF. Do not apply face blur, pixelation, masks or identity replacement merely because a person appears on camera or because footage is selected for localization. Face detection used for framing must not silently become face obscuring or a real-world identification database.

CUSTOMER_PII_DEFAULT=REDACT_FOR_PUBLICATION. Avoid capturing customer names, residential addresses and personal contact details first. When present, remove confirmed identifying customer names, addresses, personal phone/email, account/payment details and authentication/security material from public versions. Apply coordinated audio, frame, captions, cover/thumbnail, transcript-export and metadata treatment. Preserve useful dialogue and visible reactions around the removed spans rather than blurring everyone or destroying the whole story.

These are BRIO publication policies, not a statement that recording/publication law is identical in every location. Existing case-specific rights, sensitive setting, minor and platform review remains; it does not authorize blanket face blurring. A street name, public venue or unrelated common word is not automatically a customer's address/name. Customer context and detection confidence matter; uncertain cases enter review rather than exposing a likely identifier or cutting arbitrary speech.

### 92.2 Capture-first safeguards and private source handling
Before recording, keep signup screens out of frame and plan a mute/cutaway for customer data entry. During data collection, stop or mute the live program where practical. Post-production filters cannot retract information already broadcast. If live protection cannot meet the situation's needs, record privately and release reviewed derivatives instead (91.13).

Keep authorized original masters private under the existing retention and access policy; do not destructively edit the source as part of a routine redaction. Store ordinary detection logs as category, span and internal reference rather than reproducing private values. Source transcription required for detection runs through a permitted processor; external translation/voice providers receive only the approved release input and necessary context. Redacted identifiers must not migrate into training examples, public search, metadata or translation glossaries.

### 92.3 Requested or case-specific face protection
A creator/editor with permission may select a participant and range and request blur, opaque mask, crop or cut. A documented case-specific requirement may also create that request. Record request actor, reason, subject/track, source/target ranges, geometry reference, method, strength, reviewer and version. The targeted feature is allowed; it is not an automatic global standard.

For moving subjects, track the intended face/region across occlusion, entrances/exits, shot cuts and reflections. Review loss of tracking, mask drift and one-frame gaps. Uncertain tracking means HOLD or a safer crop/cut/manual correction for the requested range, not a claimed successful anonymization. Do not alter unrelated faces. Apply the plan in final output pixels, not merely a portal overlay. Test every output aspect ratio/time map and recheck HD/UHD replacement masters.

Face masking reduces visual identification but does not by itself guarantee anonymity; voice, name, location and context can remain identifying. The requested protection scope must state whether it is face-only obscuring or broader identity protection. Preserve the default visible-face experience for footage without such a request or requirement.

### 92.4 Special-request inclusion of personal information
Ordinary identifying information may be included only through a narrow exception workflow. Examples: a creator intentionally publishes their own business contact; a consenting customer authorizes their display name in an approved testimonial; a location owner authorizes a specific public business address. A residential address or personal contact exception needs explicit subject authority, purpose and risk review. Payment or creator preference alone is not permission to disclose another person's data.

An exception names the exact subject, categories, source span or authored-text digest, reason, authorization evidence reference, permitted public fields, purpose, locales, destinations, asset/source revision, effective period and authorized reviewer. No all-PII-off checkbox. Subject authorization may come from the subject or a legitimate documented representative, not a model's inference from friendly conversation. Sensitive or disputed requests route to qualified review; absent evidence keeps redaction active.

NON_OVERRIDABLE_SECRET categories include passwords, API/OAuth secrets, security answers/phrases, payment-card/bank authentication credentials and similarly actionable financial/account-access material. A special request cannot expose those. Customer account identifiers and financial data are not treated as ordinary testimonial contact exceptions. Demonstrations use clearly synthetic, nonfunctional examples rather than real secrets. This distinction permits legitimate identifying content without creating a security bypass.

### 92.5 Exception transaction and propagation
An exception progresses REQUESTED -> REVIEW_REQUIRED -> APPROVED or DENIED, with later REVOKED/EXPIRED. Approval records the scoped actor and evidence; it does not directly publish. The redaction plan may release only the specifically approved information for the listed rendition/destinations; all unrelated identifiers remain redacted. Recompute the release-input digest and final revision, run privacy checks with that exact grant, then require final publication authorization.

At dispatch, confirm the exception still matches subject, source revision, permitted categories/spans, locale, account, purpose and time. Reject a stale, revoked, broader or foreign-owner grant. Locale or account expansion requires explicit grant expansion and new final authorization. A signed approval screen is not a waiver of external platform rules or legal restrictions.

Revocation/expiry prevents future releases and starts an impact review of already published copies. Stop affected scheduled posts; generate redacted replacements where appropriate; use existing removal workflows for emitted publications. Do not claim instant removal from all destinations or backups. Audit minimal permitted evidence and propagate suppression after restoration.

### 92.6 Privacy-safe localization and optional exceptions
The canonical private transcript may contain identifiers required for source fidelity. The translation input is a separate release-scoped version. Default path substitutes neutral placeholders or excludes spans before language processing and verifies the target result. Never restore a name from context, pronunciation dictionary, retrieval or back-translation. A translated subtitle file with clean text does not sanitize its original-language audio track.

A valid exception can allow one approved display name in specified Spanish and English outputs while leaving the person's phone/address redacted. Another language must not inherit that permission by copying a glossary or sharing the Story ID. If a media-to-media dub needs original audio, use the exception-aware protected media input and enforce speaker voice rights separately. An identifying-name exception is not synthetic voice permission.

### 92.7 Portal behavior and audit evidence
Keep review cards simple: 'Customer information removed' plus a restricted detail view, 'Face protection: not requested' or the selected request, and 'Personal-info exception: pending/approved for this version'. Default previews for ordinary reviewers show the protected version. Viewing the unredacted original requires separate source permission; toggling preview visibility must not alter the publication artifact.

The creator may request targeted face protection, flag a missed identifier, or request scoped inclusion with a reason and authorization evidence. Only approved roles can decide exceptions. A source viewer cannot publish merely because they can see private footage. Notification emails include categories and review links, never the actual sensitive value. Timecoded comments and support exports follow the same protection rules.

### 92.8 Implementation, tests and completion status
Extend privacy_spans and add privacy_policy_versions, privacy_exception_grants and face_protection_requests (Appendix H). Keep visual-identity protection optional while customer-identifier detection/redaction runs in the default release pipeline. Reference helpers and synthetic tests are examples of policy behavior, not a deployed anonymizer or language detector.

Acceptance must prove: visible faces stay unaltered without a request; a requested face is obscured across frames; default customer names/addresses/contact are removed from all output channels; uncertainty holds; eligible scoped exceptions work; secrets cannot be exempted; exception mismatch/expiry/revocation blocks; different locales do not inherit private fields; approval changes propagate; and clean HD rendering does not undo protection. Link PRIV-001 onward, MED-010 and LOC tests. Actual media, human and production gates remain NOT_RUN until exercised against representative authorized fixtures.

This chapter supersedes the earlier ambiguous name-plus-address-only default and the launch kit's shorter privacy clarification. It does not replace the original privacy, rights or preservation chapters; it makes their exact default and permitted exception behavior explicit throughout this edition.
