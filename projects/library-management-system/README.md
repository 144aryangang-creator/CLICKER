# Library Management System

**Project status: ACTIVE — requirements discovery and system design.**

## Confirmed project objective
Build a new Library Management System application using the existing E-Granthalaya library records and the QR codes already generated for those records, while also improving the existing E-Granthalaya system/workflows.

The user has explicitly confirmed that the Excel and QR work is the starting data asset for this project. **The relationship between the new application and E-Granthalaya is currently UNDECIDED.** The user selected “undecided” on 24 December 2026; no additional details were supplied. No replacement, companion, integration, parallel-running or migration model has been approved.

## Existing Excel and QR assets — located in ChatGPT Library
The prior work has been located and is now part of this project's confirmed source inventory:

- Original input: `E - Granthalaya  Clean data with QR  .xlsx`
- Completed full workbook: `E_Granthalaya_with_Row_QR.xlsx`
- Four split workbooks:
  - `E_Granthalaya_QR_Part_1_of_4.xlsx`
  - `E_Granthalaya_QR_Part_2_of_4.xlsx`
  - `E_Granthalaya_QR_Part_3_of_4.xlsx`
  - `E_Granthalaya_QR_Part_4_of_4.xlsx`
- QR image archive: `E_Granthalaya_QR_Codes.zip`
- QR generation/validation manifest: `E_Granthalaya_QR_Manifest.csv`

The files are in the user's ChatGPT Library root (not yet copied into this GitHub repository). Preserve those originals and work from copies.

## Confirmed QR-generation decisions and recorded results
- Source sheet: `Sheet1`.
- Approximately **19,045 records** were processed; the earlier completion record reports 19,045 QR images generated and verified.
- QR output was placed in **column Z**.
- Each row's QR payload contains columns **A–Y**, in original order, including blank cells; headers are excluded. No field was intentionally omitted or shortened.
- QR encoding: UTF-8, standard QR Code Model 2, black on white with a quiet zone. Error correction was selected to balance readability and the larger payloads.
- Four split workbooks retain the header and QR column Z.
- The earlier compatibility goal was scanning with both older and newer QR-capable scanners. A 1D-only barcode scanner cannot read a QR code; actual device models still need testing.
- The QR manifest records source sheet row, serial number, accession number, QR image filename, payload byte count, QR version and error-correction level.

These are records of the earlier data-preparation task. Before using the payload as the permanent application identifier or database key, inspect representative decoded values and agree a stable item-ID design. The QR currently carries the row's A–Y data, not a confirmed application URL or API identifier.

## Project boundaries
Two connected workstreams:
1. **New application:** define and build a usable Library Management System around the existing catalogue/stock records and QR labels.
2. **E-Granthalaya improvement:** assess the existing deployment and identify which workflows, data quality issues or capabilities should be improved.

Do not assume that E-Granthalaya source code, database access, APIs, export/import capability or modification permissions are available. The architecture decision must follow an assessment of the existing deployment, user needs, data flows and technical constraints.

## Initial discovery and design priorities
- Inspect the original workbook and all four split workbooks; reconcile row counts, headers, unique accession numbers and QR manifest coverage.
- Profile the catalogue columns and identify the authoritative item/accession identifier.
- Decode a sample of QR codes and compare payload values byte-for-byte with their source rows.
- Define how the app will look up a book/item after a QR scan. Prefer a stable unique item ID mapped to a database record; do not assume the current full-row payload is the final long-term format.
- Document existing E-Granthalaya version, hosting, modules, configuration, customisations, pain points and available integration/export methods.
- Compare replacement, companion/parallel, integration and staged-migration approaches only after gathering enough evidence to make a meaningful recommendation.
- Define users, roles, workflows, reports, security, backups, deployment and acceptance criteria.
- Plan data cleaning, deduplication, migration, validation and rollback before importing or changing production records.

## Key project files
- [Master Context](MASTER_CONTEXT.md) — confirmed facts, source inventory, open decisions and project rules.
- [Initialization Handoff](chats/2026-12-24_project-initialization_HANDOFF.md) — original project setup.
- [QR and E-Granthalaya Scope Confirmation](chats/2026-12-24_qr-data-scope-confirmation_HANDOFF.md) — confirmed relationship between the prior workbook/QR work and this project.
- [Architecture Status Handoff](chats/2026-12-24_architecture-status-undecided_HANDOFF.md) — records the user's undecided selection.

## Working rules
Preserve source workbooks and QR assets unchanged. Keep original, working, validated and output data separate. Do not invent library records or requirements. Do not use a row number as a permanent identifier without validation. No live-system changes or bulk imports until scope, backups and verification are agreed.
