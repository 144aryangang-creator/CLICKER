# Library Management System

**Project status: ACTIVE — requirements discovery and system design.**

## Confirmed project objective
Build a **new, standalone Library Management System application** using the existing library catalogue data and the QR codes already generated for those records.

The user has clarified that nothing needs to be done to the existing E-Granthalaya system. E-Granthalaya is relevant only as the provenance of the existing Excel/QR data. The new application must be developed independently.

**Out of scope:** modifying, maintaining, assessing, integrating with, or planning a migration from the existing E-Granthalaya system. Do not treat this project as an E-Granthalaya upgrade or extension.

## Confirmed cost constraint
The user requires the infrastructure and application to be **free to build and free to use**.

Project rules:
- Prefer free/open-source development tools and no-cost hosting/database tiers.
- Do not introduce subscriptions, paid APIs, paid domains, paid email/SMS or paid add-ons by default.
- Do not enable a paid plan, pay-as-you-go billing, or a usage-based service without the user's explicit approval.
- Keep usage within free quotas; design safe limits and monitor usage.
- Explain any free-tier limits, inactivity rules, export restrictions or missing backup features before choosing a provider.
- Keep the database portable and maintain independent backups so the project can be moved if a provider changes its free offering.
- "Free" does not remove costs for existing computers, electricity, internet connectivity or optional hardware.

## Provisional free infrastructure direction
**PROVISIONAL — subject to confirming requirements and checking account eligibility before setup.**

A promising first deployment is:
- **Frontend:** React + TypeScript, built as a static application.
- **Hosting:** Cloudflare Pages (use its free pages.dev address initially; no paid domain).
- **Backend/API:** Cloudflare Workers on the free plan.
- **Database:** Cloudflare D1 (SQLite).
- **Code/version control:** GitHub.
- **Local development:** free tools such as Node.js, Git and Visual Studio Code.
- **File storage:** do not add object storage initially; assess an optional free allowance only if book covers or other uploaded files are actually needed.

Current published Cloudflare free limits checked on 24 December 2026 include Workers at 100,000 requests/day and 10 ms CPU time/request, and D1 at 5 GB total storage, 5 million rows read/day and 100,000 rows written/day. These are provider quotas, not a lifetime price guarantee. See:
- https://developers.cloudflare.com/workers/platform/limits/
- https://developers.cloudflare.com/d1/platform/pricing/
- https://developers.cloudflare.com/pages/platform/limits/

Do not create a Cloudflare account, enable billing, or deploy anything until the user is being guided through the steps and the free-plan/billing settings are visible. Supabase is not the preferred default because its free projects can pause after seven days of low activity; see https://supabase.com/kb/faqs/platform/free-project-pausing.

## Existing Excel and QR assets — located in ChatGPT Library
The prior work has been located and is part of this project's confirmed source inventory:

- Original input: E - Granthalaya  Clean data with QR  .xlsx
- Completed full workbook: E_Granthalaya_with_Row_QR.xlsx
- Four split workbooks: E_Granthalaya_QR_Part_1_of_4.xlsx through E_Granthalaya_QR_Part_4_of_4.xlsx
- QR image archive: E_Granthalaya_QR_Codes.zip
- QR generation/validation manifest: E_Granthalaya_QR_Manifest.csv

The files are in the user's ChatGPT Library root (not yet copied into this GitHub repository). Preserve those originals and work from copies.

## Confirmed QR-generation decisions and audit status
- Original sheet: Sheet1; 19,045 catalogue records, 26 columns A–Z.
- A–Y contain catalogue fields; column Z is headed QR. The original QR cells are blank; in the completed workbook the QR images are picture objects anchored in column Z.
- Prior task record reports 19,045 QR images generated. The completed workbook currently contains 19,045 embedded PNG images in column Z.
- Four sampled embedded QR images (first, second, middle and last) decode and match their corresponding source A–Y rows exactly. Full image-by-image validation is still pending.
- The separate QR ZIP and its manifest appear misaligned: the ZIP includes a QR for the heading row and stops at serial 19,044, omitting serial 19,045. The first manifest entry contains header fields. Do not use this archive/manifest as authoritative until reconciled.
- The QR payload contains row fields A–Y as comma-separated UTF-8 text, not a confirmed URL or compact application identifier.
- **No QR labels have been printed or attached to physical books.** The existing QR workbook, ZIP and manifest are unissued preparation assets only. We are free to design a new QR format for the new app. Preserve the old files as source history, but do not regard them as live label identifiers. Generate final QR labels only after the app's permanent physical-copy ID scheme is approved and tested.

See [Preliminary Data Audit](DATA_AUDIT_PRELIMINARY.md) for counts and reconciliation evidence.

## QR label decision
No QR codes have been printed or stuck onto books. Therefore no existing physical labels need backward compatibility. We can create a clean app-native QR payload after choosing permanent copy identifiers. Prefer a compact, stable identifier that does not depend on a temporary website domain; decide whether it should be an app-specific token or a URL only after confirming scanning devices and user workflow. Do not generate the final label set until this decision is documented.

## Project scope
The project consists of one workstream:

**New standalone application:** design and build a complete Library Management System using the existing catalogue data and QR labels as initial data assets. The app's own database, business logic, users, permissions, workflows, reports, security, backups and deployment must be designed for the new system.

The existing E-Granthalaya application is not part of the implementation scope. Do not assume a connection to it or plan changes to it.

## Build sequence
See [Build Plan](BUILD_PLAN.md) for the step-by-step delivery stages and current next action.

## Key project files
- [Master Context](MASTER_CONTEXT.md) — confirmed facts, source inventory, scope and open requirements.
- [Build Plan](BUILD_PLAN.md) — staged build steps, free infrastructure guardrails and provisional stack.
- [Preliminary Data Audit](DATA_AUDIT_PRELIMINARY.md) — initial workbook profile and QR reconciliation issue.
- [QR and Scanner Design](QR_SCANNER_DESIGN.md) — proposed common token and mobile/USB scanning paths.
- [Initialization Handoff](chats/2026-12-24_project-initialization_HANDOFF.md) — original project setup.
- [Standalone Scope Confirmation](chats/2026-12-24_standalone-scope-confirmation_HANDOFF.md) — user instruction establishing the standalone scope.
- [Free Infrastructure Requirement](chats/2026-12-24_free-infrastructure-requirement_HANDOFF.md) — zero-cost requirement and provisional infrastructure plan.
- [Dual Scanner Requirement](chats/2026-12-24_dual-qr-scanner-requirement_HANDOFF.md) — confirms mobile camera and USB QR scanner support.

## Working rules
Preserve source workbooks and QR assets unchanged. Keep original, working, validated and output data separate. Do not invent library records or requirements. Do not use a row number as a permanent identifier without validation. Do not modify or integrate with the existing E-Granthalaya system. No bulk import into the new app until the data mapping, validation and rollback approach are agreed.


## Confirmed scanning requirement
Staff will use both mobile cameras and USB QR scanners. See [QR and Scanner Design](QR_SCANNER_DESIGN.md) for the shared token flow, proposed payload and hardware acceptance tests.
