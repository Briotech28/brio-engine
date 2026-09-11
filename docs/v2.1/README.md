# V2.1 implementation reference

This is the actual source repository. Imported specification targets are not
runtime code, applied migrations, account entitlements or live acceptance.

Start with the root AGENTS.md, CURRENT_IMPLEMENTATION_BASELINE.md,
IMPLEMENTATION_SEQUENCE.md and BUILD_STATUS.md. V2_CONTRACTS.json defines target
vocabularies; LOCALIZATION_ARCHITECTURE.md and D2D_PRIVACY_CLARIFICATION.md retain
the full policy contracts. CURRENT_BUILD_STATE_V2.md is a historical snapshot;
its unknown local repository state is superseded by the observed B01 baseline.

Source: BRIO_V2_Engineering_Release, V2.1-RC1, 2026-09-10, read locally on
2026-09-11. The four named contract/history files were copied verbatim from
the approved package. Root AGENTS.md and these implementation notes faithfully
adapt README.md, AGENTS.md, START_HERE_CODEX.md and CODEX_HANDOFF_V2.md to this
repository and the user's B01 instructions. Their specification-workspace B00
instructions do not authorize production access in this implementation task.

Only the eight requested source files were read. Binder chapters, the target
97-table dictionary, API contracts, backlogs and 282-case acceptance catalogue
were not imported or executed. Obtain the relevant approved documents before
implementing those packets; do not invent missing requirements. The package's
reference tests are not application tests. No PDFs, media or credentials belong
in this documentation import. Vendor statements in the imported snapshot are
dated design inputs and require separate verification before integration.

## Local foundation checks

From the repository root, with Python 3.12 and Git available:

```text
python scripts/check_repository.py
python scripts/scan_secrets.py
python -m unittest discover -s tests -v
```

These commands use only the standard library, fake database calls and local
files. They do not install packages, start services or contact providers.
The API tests isolate import-time dependencies with narrow test doubles and
exercise existing endpoint functions; they do not certify FastAPI HTTP routing,
psycopg connectivity or production readiness. CI additionally installs the
existing api/requirements.txt and imports the real application with no DB call.
No production environment or credentials are needed. Existing runtime dependency
versions are unpinned; reconciliation and reproducibility belong to B02.

CI runs on pull requests and branch pushes excluding main, production and
production/**. No tag/deploy trigger exists. The scanner is a lightweight
heuristic over tracked and nonignored untracked files; it never prints matched
values. It is not a full Git-history audit or a guarantee of secret absence.

BUILD_STATUS records local checks separately from live acceptance. B01 is
reversible by discarding its added files; it changes no runtime or database.
