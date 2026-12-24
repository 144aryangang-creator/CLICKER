# Master Context — Library Management System

## Project status
**OVERALL LMS: ACTIVE — requirements discovery and system design. CAPT label-production workstream: COMPLETE and delivered on 24 December 2026.**

## Confirmed project objective and scope
The user has confirmed that the project is to build a **new, standalone Library Management System application**.

The existing Excel catalogue and QR codes created in the earlier data-preparation task are the starting data assets. The user explicitly clarified that nothing needs to be done with the existing E-Granthalaya system; the new application is to be created independently.

### Explicitly out of scope
- Modifying or upgrading the existing E-Granthalaya application.
- Maintaining or troubleshooting the existing E-Granthalaya application.
- Assessing its version, hosting, modules, configuration or customisations.
- Integrating the new application with E-Granthalaya.
- Running the two applications in parallel as a planned operating model.
- Planning replacement or migration of the existing E-Granthalaya application.

E-Granthalaya is referenced only to identify the origin/context of the supplied catalogue and QR data. Do not treat it as a system dependency.

The project folder is projects/library-management-system/.

## Confirmed cost constraint — ZERO COST BY DEFAULT
The user requires the infrastructure and the system to be free to create and use.

### Cost guardrails
- Use free/open-source tools and free hosting/database tiers wherever practical.
- No paid subscriptions, paid APIs, paid domains, paid email/SMS, paid add-ons or paid hosting by default.
- Never enable billing, pay-as-you-go or a paid tier without the user's explicit approval.
- Make free-tier quotas and limits visible; design for graceful operation within them.
- Check whether any signup or product activation requires a payment card, billing profile or pay-as-you-go setting before guiding the user through it.
- Prefer common formats and a portable database schema; avoid provider-specific lock-in where practical.
- Design and test independent exports/backups. Do not store production member data, credentials or database exports in the source-code repository.
- Treat any future paid requirement as a separate decision. Do not silently incur charges.
- Existing computer hardware, electricity, internet service and optional scanners/printers may still have costs; do not describe those as free.

## Confirmed completely offline requirement — operational system

The user explicitly requires the new LMS to be **completely offline**. This supersedes the earlier proposal to use Cloudflare Pages, Workers and D1. Do not build the operational system on cloud hosting or a cloud database.

Runtime guardrails:
- The LMS must work with the internet/WAN disconnected.
- No online login, cloud database, external API, CDN, web font, telemetry or analytics.
- All executable application assets, QR decoding libraries, data and configuration are locally available.
- The application database is stored on the host computer's local disk and accessed only by its local backend.
- If multiple devices are needed, they communicate over the library's private Wi-Fi/LAN without internet.
- Backups are local/removable and restore is tested.
- No paid service or recurring hosting dependency.

Proposed local stack (not yet approved/deployed):
- React + TypeScript interface, built to local static assets.
- Python + FastAPI backend, running on a library-owned host computer.
- SQLite local database, accessed only through the backend; never open the database file directly from client devices or a shared network folder.
- Local HTTPS or a small native offline scanner app for mobile camera scanning, subject to target-device tests.
- USB QR reader in HID keyboard-emulation mode.
- Free/open-source tooling and locally stored installers/packages.

A local Wi-Fi router/access point can provide device-to-host communication without internet service. If only one computer is required, use localhost and no LAN.

Official browser security reference for mobile camera:
https://developer.mozilla.org/en-US/docs/Web/API/MediaDevices/getUserMedia
The browser camera API requires a secure context (normally HTTPS or localhost) and user permission. A plain HTTP LAN IP address is not automatically secure. Test local HTTPS trust on the actual phones, or use a native offline scanning app if needed.

See OFFLINE_ARCHITECTURE.md for topology, camera security, local backups and offline acceptance tests. The earlier free-tier/cloud proposal is preserved only as a superseded planning record in chats/2026-12-24_free-infrastructure-requirement_HANDOFF.md.

## Confirmed source assets in ChatGPT Library
The prior QR-code work has been located. These files are stored in the user's ChatGPT Library root, not yet in this GitHub repository:

| Asset | File |
|---|---|
| Original input workbook | E - Granthalaya  Clean data with QR  .xlsx |
| Full workbook with row QR codes | E_Granthalaya_with_Row_QR.xlsx |
| Split workbook 1 | E_Granthalaya_QR_Part_1_of_4.xlsx |
| Split workbook 2 | E_Granthalaya_QR_Part_2_of_4.xlsx |
| Split workbook 3 | E_Granthalaya_QR_Part_3_of_4.xlsx |
| Split workbook 4 | E_Granthalaya_QR_Part_4_of_4.xlsx |
| QR image archive | E_Granthalaya_QR_Codes.zip |
| QR manifest | E_Granthalaya_QR_Manifest.csv |

Preserve these files unchanged. Use copies for inspection, conversion and development. Do not assume they have been committed to GitHub.

## Confirmed workbook and QR preparation facts
Prior task record:
- Worksheet: Sheet1.
- Approximately 19,045 records were processed.
- The completed source workbook contains 19,045 embedded QR images. All 19,045 image anchors were structurally mapped one-to-one to their corresponding catalogue rows for the CAPT print batch.
- QR output column: Z.
- QR payload: columns A–Y, original order, including blank cells; header row excluded. No intentional truncation.
- Encoding and appearance: UTF-8; standard QR Code Model 2; black on white; quiet zone maintained; error correction selected for payload size/readability.
- Four split workbooks were produced, each retaining the header and QR column Z.
- The compatibility objective was QR scanning on older and newer QR-capable scanners. A 1D-only barcode scanner cannot read QR codes; test the actual scanners before deployment.
- The manifest records source sheet row, serial number, accession number, QR PNG filename, payload UTF-8 byte count, QR version and error-correction level.

Important design qualification:
The QR currently contains the row's A–Y data. It is not confirmed to contain a URL, API endpoint or compact permanent application identifier. Do not silently redesign or regenerate labels. First inspect and decode sample QR codes, compare them to their source rows, and decide how existing printed labels will be supported by the new application.

## New application — candidate capabilities to validate
Design and build an independent application around the existing library records and QR labels. Candidate modules include:
- Catalogue and item search/details.
- Bibliographic title records and individual physical-copy records.
- Accession/item tracking and QR scanning.
- Member management and member history.
- Issue, return and renewal workflows.
- Reservations/holds, if required.
- Fines/fees, if required.
- Inventory and stock verification.
- Dashboards and reports.
- User roles, permissions and audit history.
- Data import/export, backup and recovery.

These are candidate capabilities, not all approved requirements. Confirm scope with the user before implementation.

## Priority validation tasks for existing data
1. Inspect the original workbook and all four split workbooks.
2. Confirm actual record counts, column headers, data types, blanks, duplicate records and duplicate accession numbers.
3. Confirm whether accession number is unique and stable for each physical copy; distinguish bibliographic title records from individual item/copy records.
4. Decode a representative QR sample and compare each decoded payload with the corresponding A–Y source cells, preserving original order and blank values.
5. Reconcile the QR manifest with the archive and workbook: image coverage, missing images, duplicate filenames, row mapping, QR versions and error correction.
6. Decide whether the current full-row QR payload can be supported as-is or whether the new application should resolve it to a stable internal item ID. Maintain backward compatibility with existing printed labels wherever feasible.
7. Establish a repeatable, auditable initial import process with dry-run, validation report, duplicate handling and rollback.

## Requirements — OPEN
- Library/institution name, type, number of branches and operational scale.
- Primary problems the new application must solve.
- User types and roles (librarian, staff, member, administrator, etc.).
- Required catalogue fields and cataloguing conventions.
- Required circulation workflows: issue, return, renewal, reservation and fine rules.
- Item/member identifiers and duplicate-handling rules.
- Scanner models, camera/mobile scanning needs, label sizes and printers.
- Host-first rollout is confirmed: one main computer first, with authorised staff computers and phones added later over local Wi-Fi/LAN. The host computer OS/specifications, exact client device list and network details remain open.
- Host computer operating system/specifications and local network details.
- Mobile phone OS/browser and USB QR scanner model.
- Local HTTPS certificate onboarding or native scanner-app preference.
- Privacy, security, audit trail, backup, recovery, maintenance and support.
- Timeline, budget, deliverables and acceptance criteria.

## Operating rules
- Keep this project isolated from other CLICKER projects.
- Preserve source files and original QR assets unchanged.
- Separate sources/original/, data/working/, data/validated/ and outputs/ as needed.
- Do not invent records, users, transactions or requirements.
- Label statements CONFIRMED, PROVISIONAL, OPEN, ASSUMPTION or SUPERSEDED.
- Do not treat spreadsheet row number as a permanent identifier without validation.
- Do not alter existing QR payloads or printed labels without an explicit, tested compatibility plan.
- Do not modify, maintain, assess or integrate with the existing E-Granthalaya system.
- Do not perform bulk import into the new app without an agreed data mapping, validation, backup and rollback plan.
- Do not activate paid infrastructure or billing without explicit user approval.
- Never commit member records, passwords, session secrets or production database exports to GitHub.
- Update this context and README as decisions are confirmed.

## Next steps
1. Complete a structured inspection of the original workbook, completed workbook, four parts, QR archive and manifest.
2. Produce a data dictionary and data-quality report.
3. Confirm the library/institution type, user roles and essential day-to-day workflows.
4. Confirm the host computer's operating system and hardware specifications, plus the target phone/browser and USB scanner models.
5. Confirm the required library workflows, staff roles, catalogue fields, circulation rules and reporting needs.
6. Complete the data dictionary and import-validation rules, including physical-copy versus title relationships and duplicate handling.
7. Decide how the existing full-row QR payloads will be resolved by the new LMS, separately from any future app-native QR-token format.
8. Finalise the local host, LAN, mobile-camera security, backup and restore design, then build and test the application using validated copies of the catalogue data.


## Preliminary source-data audit (24 December 2026)
A structured inspection of the original workbook and QR artifacts found:
- Sheet1 has 19,045 data rows and 26 columns A–Z. A–Y are catalogue fields; Z is labelled QR.
- Serial No. and Accession Number are populated and unique in the inspected original workbook. Both Hindi and English data are present.
- 548 repeated ISBN + Title combinations occur across rows; physical-copy records must remain separate from title-level records.
- The completed workbook has 19,045 embedded QR picture objects anchored in column Z. All image anchors were structurally mapped one-to-one to their source data rows for label generation. Representative QR symbols from the beginning, middle and end of the output were decoded and matched to source records; do not state that all 19,045 were individually decoded. The independent ZIP/manifest discrepancy remains documented and that archive is not the authoritative source for the print batch.
- The separate QR ZIP and manifest include a header-row QR and stop at catalogue serial 19,044, omitting serial 19,045. Do not treat them as the authoritative mapping until reconciled.
- In the original workbook, QR cells in column Z are blank; the completed workbook holds QR codes as embedded pictures.

Detailed evidence and field-level completeness counts are in DATA_AUDIT_PRELIMINARY.md.

## Current build stage
The CAPT dual-sticker print-preparation workstream is complete and closed. For the separate offline LMS application, the preliminary source-data structural profile is complete; a full data dictionary, title/copy relationship rules, final import mapping and application requirements remain open. The 19,045 QR image anchors were mapped one-to-one for the print batch, while the independent QR ZIP/manifest discrepancy remains documented. Do not deploy cloud infrastructure or import live data before the source mapping and validation rules are approved.


## Confirmed QR deployment status (24 December 2026)
The user confirmed that **none of the generated QR labels have been printed or attached to physical books**.

Consequences:
- There is no deployed physical QR-label set that the new application must preserve.
- The existing QR-enabled workbook, standalone ZIP and manifest remain historical preparation artifacts only.
- The separate ZIP/manifest alignment discrepancy does not block the new application; preserve it as a documented issue, but do not use that set for production labels.
- Design a new app-native QR payload after defining the permanent physical-copy identifier and confirming scanning devices/workflow.
- Prefer a compact, stable identifier that does not depend on a temporary free hosting domain. Whether to encode a token or URL remains an open design choice.
- Do not generate the final batch of QR labels before the item-ID design and sample scanning test are approved.


## Confirmed scanner requirement and proposed QR design (24 December 2026)
The user confirmed that staff will use **both mobile camera and USB scanner**.

Proposed common scan flow:
- Mobile browser opens the LMS scan screen, requests camera permission over HTTPS, decodes the QR locally and sends the decoded text to the common token resolver.
- A QR-capable USB reader in HID keyboard mode types the decoded text into a dedicated focused input. Its Enter/CR or Tab suffix behavior must be checked on the actual device.
- Both routes call the same token parser and physical-copy lookup. Scanning alone does not perform issue/return or bypass authentication.

Proposed but unapproved token format: `LMS1-<UUIDv4>`. Use a random opaque token stored against one physical-copy record; keep the internal database ID and catalogue accession number as separate fields. QR payload should not contain member data, full catalogue rows, or a temporary hosting URL. The token remains valid if the app domain/host changes.

Camera access reference: https://developer.mozilla.org/en-US/docs/Web/API/MediaDevices/getUserMedia. Camera access requires a secure context (normally HTTPS) and user permission.

Do not select the final camera-scanning package yet; check license, maintenance status, compatibility and lifecycle handling before implementation. USB HID keyboard input is handled separately from the camera decoder.

See QR_SCANNER_DESIGN.md and chats/2026-12-24_dual-qr-scanner-requirement_HANDOFF.md. Final token format and hardware compatibility are OPEN pending sample tests.


## Offline topology — CONFIRMED
The user confirmed one main host computer first, with other staff computers and phones added later over the same local Wi-Fi/LAN. Normal operation must remain possible with internet/WAN disconnected. The mobile camera path still requires testing with trusted local HTTPS or a native offline scanning app. Do not create cloud resources.


## Confirmed device rollout topology (24 December 2026)
The user chose rollout option 3: **one main computer first, with other devices added later**.

Confirmed rollout plan:
1. The main library computer is the first host and stores the local database.
2. The first release can be operated from that host computer.
3. The software must be designed from the start as a local client/server application, so authorised staff computers and phones can later connect over the same local Wi-Fi/LAN.
4. The LAN must continue to work with the internet/WAN disconnected. The Wi-Fi router is only a local access point; internet service is not a dependency.
5. The database remains on the host's local disk and is accessed only through the local backend/API. Client devices must never open a shared database file directly.
6. Add clients only after the host-only workflow and backup/restore have been tested.

The operating system and specifications of the host computer remain OPEN. The current device rollout does not imply the user has confirmed Windows or any specific hardware.


## Abandoned task — CAPT. QR sticker workbook layout (24 December 2026)
The user explicitly instructed that the idea of creating a sticker-format Excel workbook with a separate CAPT. + accession number + class number heading for every QR code be scrapped after reviewing a 20-record sample. Do not continue that formatting approach or generate a 19,045-record sticker workbook unless the user explicitly requests a new design. The generated sample is a rejected review artifact only. The original E-Granthalaya workbook and QR images were not modified. Missing class numbers must not be inferred or filled. No replacement sticker layout has been requested. See `chats/2026-12-24_CAPT-sticker-layout-abandoned_HANDOFF.md`.


## Confirmed CAPT dual-sticker PDF format (24 December 2026)
The user supplied a visual reference and approved the first-20-record sample PDF, then instructed that the same layout be produced for all source QR records. This later decision creates a distinct approved output path and does not reinstate the earlier abandoned Excel sheet layout.

**Per source record:** two separate 1 × 1.5 inch stickers, paired side by side:
1. **Spine barcode sticker:** CAPT identity/logo, LIBRARY, BHOPAL, CLASS NO. (source column S), BOOK NO. (source column U), ACC. NO. (source column B), and a Code 128 barcode generated from the exact accession number string.
2. **Full-detail QR sticker:** CAPT LIBRARY heading, the original embedded QR image from column Z, ACC. [source accession number], and FULL DETAILS.

**Authoritative source:** ChatGPT Library workbook E_Granthalaya_with_Row_QR.xlsx, worksheet Sheet1, data rows 2–19046. The source workbook has 19,045 records and 19,045 embedded QR images. The sample generation inspected the first 20 records and confirmed the first 20 embedded QR images decode.

**Data preservation:** do not edit the source workbook or catalogue values; preserve leading zeroes; do not infer values; leave missing Class No./Book No. fields blank; do not insert "MISSING"; reuse original QR bitmaps/payloads. Code 128 is an additional symbol generated from the exact Accession Number value and does not replace the original QR.

**Approved sample QA:** first 20 records, 40 stickers, 4 A4 pages. The rendered Code 128 barcodes and original QR codes were decoded successfully and matched the source values. The user approved the sample.

**Full-batch status:** GENERATED AND DELIVERED on 24 December 2026. Four A4 PDFs cover all 19,045 records, producing 19,045 spine barcode stickers plus 19,045 full-detail QR stickers (38,090 total) over 3,809 pages. Part ranges: 00001–04760 (952 pages), 04761–09520 (952 pages), 09521–14280 (952 pages), and 14281–19045 (953 pages). A CSV manifest and print instructions accompany the four PDFs in a ZIP bundle. The original workbook was read-only; original QR image bytes were reused. Sampled rendered pages at the beginning, middle and end each decoded all five original QR payloads and all five Code 128 accession barcodes, matching the corresponding source records. PDF page counts, sequential ranges, ZIP integrity and visual layout were checked. Print files were delivered in the conversation but not committed to GitHub because of their size. See chats/2026-12-24_CAPT-sticker-full-batch-generated_HANDOFF.md.

This print-output QR format is separate from the still-unapproved future app-native LMS1-<UUIDv4> QR-token design. The fact that a sample is approved does not mean labels have been physically printed or attached.


## Branch workstream closeout — 24 December 2026
The user confirmed the current branch work is complete. The CAPT two-sticker-per-book print batch has been generated, verified within the documented QA scope, delivered in the conversation and documented in `chats/2026-12-24_CAPT-sticker-full-batch-generated_HANDOFF.md`. Its large PDFs were deliberately not committed to GitHub. The source workbook was not modified, and there is no confirmation that labels have been physically printed or attached.

This closes only the CAPT label-production workstream. The standalone, zero-cost, completely offline Library Management System remains an active project. Do not mark the whole LMS as complete. The confirmed device rollout is one host first, followed by LAN-connected client devices. The next application work is to establish host specifications and requirements, then complete data mapping and offline application design. The branch documentation was updated; `main` remains untouched.
