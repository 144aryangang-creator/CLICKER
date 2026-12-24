# Build Plan — Completely Offline Library Management System

**Status:** CAPT dual-sticker print batch COMPLETE and delivered. The separate offline LMS application remains in requirements discovery/design; its build is not complete.  
**Cost target:** ₹0 recurring software, cloud, hosting or internet-service dependency  
**Operating mode:** Fully offline

## How we will work
We will build this step by step. I will explain each action, provide the exact commands or screenshots needed, and check the result before moving to the next stage. No programming knowledge will be assumed.

## Non-negotiable offline and cost rules
1. The finished application must work with the internet disconnected.
2. No cloud hosting, cloud database, online login, external APIs, analytics, telemetry, online fonts or CDN assets at runtime.
3. Use free/open-source software and local infrastructure.
4. No paid subscriptions, domains, hosted databases, SMS, email or paid add-ons.
5. Do not enable a paid service or incur charges.
6. Store the operational database on the local host computer, not in GitHub or a shared network folder.
7. Keep backups and installers on local/removable media; test restore.
8. Development may require downloading tools before offline deployment. If the build machine must also remain offline during setup, prepare a USB installation bundle.
9. Existing hardware, electricity and optional printer/scanner costs may still exist; do not call those zero-cost.

## Proposed architecture (to validate)
- Local host computer runs Python/FastAPI backend and holds the SQLite database.
- React + TypeScript interface is compiled into static files and served by that local backend.
- First operate on the main host computer; keep the backend/API LAN-ready so other devices can be added later over local Wi-Fi/LAN without moving the database.
- USB QR scanner uses keyboard/HID input.
- Mobile camera scans from a local HTTPS page trusted by the phone, or from a small native offline scanning app if local browser certificate setup is unsuitable.
- The app stores all libraries, scripts, fonts, images and QR decoder code locally.

See [Offline Architecture](OFFLINE_ARCHITECTURE.md) for security, local HTTPS, database and backup details.

## Stages

### Stage 1 — Source data audit (PRELIMINARY PROFILE COMPLETE; REMAINING VALIDATION OPEN)
**Goal:** Understand the Excel and QR assets.
- Confirm 19,045 records, fields, languages, missing values and data quality.
- Identify unique accession numbers and repeated ISBN/title groups.
- Separate book-title records from physical copies.
- The CAPT dual-sticker print batch for the existing workbook is complete and delivered as print-ready PDFs. Labels have not been confirmed as physically printed or attached.
- The source QR image anchors were mapped one-to-one to all 19,045 source records for that batch. The separate QR archive/manifest discrepancy remains documented; the final LMS import mapping and data dictionary are still open.
- Keep the app-native QR-token design separate from the already generated CAPT print files.
- Build the final data dictionary and import exception report.

**Deliverable:** Validated catalogue data profile.

### Stage 2 — Offline deployment requirements
**Goal:** Confirm devices and how they connect without internet.
- **Confirmed:** one main host computer first; add staff PCs and phones later over local Wi-Fi/LAN.
- Record expected number/type of future staff PCs and mobile phones before multi-device rollout.
- Android/iPhone and browser requirements.
- Whether the router/Wi-Fi network is already available and can operate without WAN.
- Confirm that the host computer can remain powered on during library operations.
- Confirm whether the build machine itself must never connect to internet, including during setup.

**Deliverable:** Host-first rollout plan confirmed; host operating system/specifications and future device list documented.

### Stage 3 — Application requirements and workflows
- Confirm the library/institution type and user roles.
- Define catalogue search, member records, issue, return, renewals and inventory.
- Confirm reservation/fine/report rules.
- Define security, audit history and data retention.
- Split launch features from later enhancements.

**Deliverable:** User-approved requirements and screen/workflow map.

### Stage 4 — Database and QR design
- Design titles, physical copies, members, staff, loans and audit tables.
- Use stable internal database IDs and a unique accession reference.
- Approve a compact app-native QR token such as LMS1-<UUIDv4>.
- Confirm USB scanner HID mode and suffix behavior.
- Test mobile camera scanning offline using local HTTPS or a native app.
- Add constraints and indexes for expected search/transaction patterns.

**Deliverable:** Database schema and tested QR proof-of-concept.

### Stage 5 — Local development environment
- Check the user's operating system and existing computer specs.
- Install/prepare the free local runtime and development tools.
- Create backend, frontend and local database.
- Bundle dependencies and assets locally.
- Add start/stop scripts and a health check.
- Run with the WAN disconnected.

**Deliverable:** App opens locally with no internet connection.

### Stage 6 — Build the minimum usable system
1. Local staff sign-in and roles.
2. Catalogue list, filters and search.
3. Item/copy detail.
4. USB QR scanning.
5. Mobile camera QR scanning.
6. Member registration and lookup.
7. Issue, return and renewal.
8. Inventory and basic reports.

Reservations, fines and public catalogue are added only if the user confirms them.

**Deliverable:** Working offline MVP with test data.

### Stage 7 — Import and verification
- Clean and map the Excel source.
- Run a dry-run import and produce exceptions.
- Import into a disposable database first.
- Reconcile source vs imported row counts.
- Verify Hindi/English text and duplicate copy/title relationships.
- Generate a small QR sample and test both scanner types.
- Generate the final QR labels only after the sample tests pass.

**Deliverable:** Validated catalogue and approved QR label batch.

### Stage 8 — Local deployment, backup and handover
- Install on the chosen local host.
- Connect authorised devices over local LAN, if needed.
- Confirm no internet access is required.
- Configure firewall and local HTTPS/native scanning.
- Configure local backups and test restore.
- Create offline installer/update bundle.
- Provide administrator and staff instructions.

**Deliverable:** Released, fully offline LMS.

## Current next action
The rollout topology is already confirmed: use one main library computer first, then add authorised staff computers and phones over local Wi-Fi/LAN without internet. Do not ask the user to choose the topology again.

Before installing tools or writing application code, establish the main host computer's operating system and hardware specifications, and confirm the initial library workflows and staff roles. Then complete the data dictionary/import mapping and approve the detailed offline architecture. No cloud account or online hosting will be created.


## Approved physical-label PDF output (separate from app-native QR-token design)
The user approved a sample based on the supplied CAPT reference image. For the existing catalogue workbook, the label-generation process is:
- Produce one 1 × 1.5 inch spine sticker and one 1 × 1.5 inch full-detail QR sticker per source record.
- Spine: CAPT identity, LIBRARY, BHOPAL, source Class No., Book No., Accession No., plus Code 128 encoding the exact accession string.
- QR: CAPT LIBRARY heading, original embedded QR image, ACC. number and FULL DETAILS.
- Source mapping in E_Granthalaya_with_Row_QR.xlsx / Sheet1: Accession Number column B, Class No. column S, Book No. column U, QR image anchored in column Z.
- No edits to the source workbook; keep every catalogue value unchanged. Do not cast accession numbers to integers or strip leading zeroes. Leave missing source values blank. Never regenerate or alter the original QR payload.
- Target: 19,045 records, 19,045 paired layouts and 38,090 physical stickers. Split into PDFs for practical printing; record clear sequential ranges and counts in a manifest.
- The first-20 sample was approved. The full batch was generated and delivered on 24 December 2026: four PDFs, records 00001–19045, 38,090 stickers total, 3,809 A4 pages. Representative beginning, middle and final pages were rendered and all five QR codes and five barcodes on each checked page decoded and matched the source. All 19,045 source QR image anchors were structurally mapped one-to-one to records, but not all 19,045 output symbols were individually scan-decoded. Part ranges, page counts and ZIP integrity were verified. Full-batch outputs are in conversation downloads and are not stored in GitHub due their size. See chats/2026-12-24_CAPT-sticker-full-batch-generated_HANDOFF.md.
- This external label set reuses existing workbook QR images; it does not decide the new LMS's internal/app-native QR token format.

The separate earlier Excel sticker-sheet approach remains abandoned. The new PDF approach is the current approved format. See chats/2026-12-24_approved-dual-sticker-pdf-process_HANDOFF.md.
