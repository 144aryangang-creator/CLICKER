# Library Management System

**Project status: ACTIVE — requirements discovery and system design.**

## Confirmed project objective
Build a **new, standalone Library Management System application** using the existing library catalogue data and the QR codes already generated for those records.

The user has clarified that nothing needs to be done to the existing E-Granthalaya system. E-Granthalaya is relevant only as the provenance of the existing Excel/QR data. The new application must be developed independently.

**Out of scope:** modifying, maintaining, assessing, integrating with, or planning a migration from the existing E-Granthalaya system. Do not treat this project as an E-Granthalaya upgrade or extension.

## Existing Excel and QR assets — located in ChatGPT Library
The prior work has been located and is part of this project's confirmed source inventory:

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

## Project scope
The project consists of one workstream:

**New standalone application:** design and build a complete Library Management System using the existing catalogue data and QR labels as initial data assets. The app's own database, business logic, users, permissions, workflows, reports, security, backups and deployment must be designed for the new system.

The existing E-Granthalaya application is not part of the implementation scope. Do not assume a connection to it or plan changes to it.

## Initial discovery and design priorities
- Inspect the original workbook and all four split workbooks; reconcile row counts, headers, unique accession numbers and QR manifest coverage.
- Profile the catalogue columns and identify the authoritative item/accession identifier.
- Decode a sample of QR codes and compare payload values with their source rows.
- Define how the new app will look up a book/item after a QR scan. Prefer a stable unique item ID mapped to a database record; do not assume the current full-row payload is the final long-term format.
- Distinguish bibliographic title records from individual physical copies.
- Define users, roles, catalogue workflows, issue/return, renewals, reservations, fines (if required), inventory, reports, security, backups, deployment and acceptance criteria.
- Plan data cleaning, deduplication, import validation and rollback for the new app's initial dataset.
- Choose the technology stack and hosting based on the new application's requirements, not the existing E-Granthalaya implementation.

## Key project files
- [Master Context](MASTER_CONTEXT.md) — confirmed facts, source inventory, scope and open requirements.
- [Initialization Handoff](chats/2026-12-24_project-initialization_HANDOFF.md) — original project setup.
- [QR and Data Scope Handoff](chats/2026-12-24_qr-data-scope-confirmation_HANDOFF.md) — data and QR history, including the superseded initial scope.
- [Standalone Scope Confirmation](chats/2026-12-24_standalone-scope-confirmation_HANDOFF.md) — latest user instruction establishing the standalone scope.
- [Architecture Status Handoff](chats/2026-12-24_architecture-status-undecided_HANDOFF.md) — historical decision record, superseded by the standalone-scope clarification.

## Working rules
Preserve source workbooks and QR assets unchanged. Keep original, working, validated and output data separate. Do not invent library records or requirements. Do not use a row number as a permanent identifier without validation. Do not modify or integrate with the existing E-Granthalaya system. No bulk import into the new app until the data mapping, validation and rollback approach are agreed.
