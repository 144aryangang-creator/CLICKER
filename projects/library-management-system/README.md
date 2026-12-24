# Library Management System

**Project status: LMS application ACTIVE — requirements discovery and design. CAPT sticker-production workstream: COMPLETE (24 December 2026).**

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

## Confirmed completely offline requirement

The user requires the finished system to work **without an internet connection**. The earlier Cloudflare Pages/Workers/D1 cloud proposal is superseded and must not be used for the operational application.

The current proposed direction is a local host computer and local database. Optional staff PCs/phones connect over the library's local Wi-Fi/LAN only. All application assets and QR decoding code are stored locally. No cloud account, public website, online login or external API is required at runtime.

See [Offline Architecture](OFFLINE_ARCHITECTURE.md) for the local-host design, offline security, backup and mobile camera constraints.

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
- All 19,045 embedded QR image objects were structurally mapped one-to-one to their corresponding source data rows by worksheet anchor. Representative QR images were decoded and checked against the source, including records sampled from the beginning, middle and end of the final print batch. This does not mean every one of the 19,045 symbols was individually decoded. See the full-batch handoff for the exact validation scope.
- The separate QR ZIP and its manifest appear misaligned: the ZIP includes a QR for the heading row and stops at serial 19,044, omitting serial 19,045. The first manifest entry contains header fields. Do not use this archive/manifest as authoritative until reconciled.
- The QR payload contains row fields A–Y as comma-separated UTF-8 text, not a confirmed URL or compact application identifier.
- **No QR labels have been printed or attached to physical books.** The existing QR workbook, ZIP and manifest are unissued preparation assets only. We are free to design a new QR format for the new app. Preserve the old files as source history, but do not regard them as live label identifiers. Generate final QR labels only after the app's permanent physical-copy ID scheme is approved and tested.

See [Preliminary Data Audit](DATA_AUDIT_PRELIMINARY.md) for counts and reconciliation evidence.

## QR label decision
The CAPT dual-sticker print batch for the existing catalogue was generated and delivered as print-ready PDFs, but the labels have not been confirmed as physically printed or attached. That batch reuses the original full-row QR images and is a separate print-preparation deliverable. The new LMS's app-native QR payload remains a distinct, unresolved design decision: choose it only after defining permanent physical-copy identifiers and confirming the application workflow. Prefer a compact, stable identifier that does not depend on a temporary website domain. Do not confuse the generated CAPT PDFs with approval of the future app-native QR format.

## Project scope
The project consists of one workstream:

**New standalone application:** design and build a complete Library Management System using the existing catalogue data and QR labels as initial data assets. The app's own database, business logic, users, permissions, workflows, reports, security, backups and deployment must be designed for the new system.

The existing E-Granthalaya application is not part of the implementation scope. Do not assume a connection to it or plan changes to it.

## Build sequence
See [Build Plan](BUILD_PLAN.md) for the step-by-step delivery stages and current next action.

## Key project files
- [Master Context](MASTER_CONTEXT.md) — confirmed facts, source inventory, scope and open requirements.
- [Build Plan](BUILD_PLAN.md) — staged build steps, offline rollout and free infrastructure guardrails.
- [Offline Architecture](OFFLINE_ARCHITECTURE.md) — local host, local database, LAN expansion, mobile camera and backup design.
- [Preliminary Data Audit](DATA_AUDIT_PRELIMINARY.md) — initial workbook profile and QR reconciliation issue.
- [QR and Scanner Design](QR_SCANNER_DESIGN.md) — proposed common token and mobile/USB scanning paths.
- [Initialization Handoff](chats/2026-12-24_project-initialization_HANDOFF.md) — original project setup.
- [Branch Workstream Closeout](chats/2026-12-24_project-branch-workstream-closeout_HANDOFF.md) — confirms the CAPT label-production workstream is complete while the standalone LMS remains active.
- [Standalone Scope Confirmation](chats/2026-12-24_standalone-scope-confirmation_HANDOFF.md) — user instruction establishing the standalone scope.
- [Free Infrastructure Requirement](chats/2026-12-24_free-infrastructure-requirement_HANDOFF.md) — zero-cost requirement and provisional infrastructure plan.
- [Dual Scanner Requirement](chats/2026-12-24_dual-qr-scanner-requirement_HANDOFF.md) — confirms mobile camera and USB QR scanner support.

## Working rules
Preserve source workbooks and QR assets unchanged. Keep original, working, validated and output data separate. Do not invent library records or requirements. Do not use a row number as a permanent identifier without validation. Do not modify or integrate with the existing E-Granthalaya system. No bulk import into the new app until the data mapping, validation and rollback approach are agreed.


## Confirmed scanning requirement
Staff will use both mobile cameras and USB QR scanners. See [QR and Scanner Design](QR_SCANNER_DESIGN.md) for the shared token flow, proposed payload and hardware acceptance tests.


## Offline deployment requirement
- Runtime must remain functional with the WAN/internet disconnected.
- Proposed backend: local Python/FastAPI service; proposed database: local SQLite file on the host computer; proposed interface: locally served React build.
- **Rollout decision confirmed:** start with one main library computer as the host, then add other computers and phones later over the same local Wi-Fi/LAN. Design the app for this expansion from the beginning.
- Phone camera scanning over a LAN requires a secure browser context; local HTTPS trust or a native offline scanning app must be tested. USB scanning is through USB HID input.
- Backups remain on local/removable storage, not cloud storage.
- No paid hosting or cloud services.

See [Offline Architecture](OFFLINE_ARCHITECTURE.md), [QR and Scanner Design](QR_SCANNER_DESIGN.md), and [Build Plan](BUILD_PLAN.md).


## Confirmed device rollout
Start with one main library computer hosting the LMS and local database. Later, add staff computers and phones through the same local Wi-Fi/LAN. The application must be designed as a client/server system from the beginning so adding devices does not require replacing the database or rewriting the application. Internet access is not required at any stage of normal use.

**Next requirement check:** identify the operating system and basic hardware of the main host computer before choosing the exact installation package.


## Abandoned work — CAPT. sticker layout (24 December 2026)
The user discontinued the proposed Excel sticker-sheet formatting for existing E-Granthalaya QR images after reviewing the 20-record sample. Do not generate the 19,045-record sticker workbook or continue that layout unless the user explicitly reopens the task with a new specification. The source workbook and QR assets remain unchanged. See [abandoned sticker-layout handoff](chats/2026-12-24_CAPT-sticker-layout-abandoned_HANDOFF.md).


## Approved CAPT dual-sticker PDF process (24 December 2026)
A later reference image and first-20-record PDF sample established a new approved print format. This is separate from the earlier abandoned Excel sticker-sheet layout. Generate two 1 × 1.5 inch stickers per record: a spine label with CAPT/LIBRARY, BHOPAL, source Class No., Book No., Accession No. and a Code 128 barcode from the exact accession string; and a full-detail label with CAPT LIBRARY, the original embedded QR image, ACC. number and FULL DETAILS. The user approved the first-20 sample and requested the full set. See [approved dual-sticker PDF handoff](chats/2026-12-24_approved-dual-sticker-pdf-process_HANDOFF.md).

**Current production status:** COMPLETE — full batch generated and verified on 24 December 2026. Total: 19,045 records, 19,045 spine barcode stickers, 19,045 full-detail QR stickers (38,090 stickers total), across 3,809 A4 pages. Four PDFs cover consecutive non-overlapping ranges: 00001–04760, 04761–09520, 09521–14280, and 14281–19045. Downloadable files were delivered in the conversation as a ZIP bundle plus individual PDFs; print files were not committed to GitHub because of their size. Source workbook data and original QR image bytes were left unchanged; blank Class No./Book No. values remain blank. See [full-batch generation handoff](chats/2026-12-24_CAPT-sticker-full-batch-generated_HANDOFF.md).


## Branch workstream closeout (24 December 2026)
The user confirmed that the completed branch work is finished. The CAPT dual-sticker batch is closed as a delivered workstream; no additional label-generation task is pending. The repository branch remains the project workspace for the separate offline LMS application, whose requirements and build work are not complete. This branch was updated; `main` was not changed. See the [closeout handoff](chats/2026-12-24_project-branch-workstream-closeout_HANDOFF.md).
