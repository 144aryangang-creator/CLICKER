# 2026-12-24 — QR Data and Initial Scope Confirmation

## Scope history
The initial project discussion described both a new Library Management System and improvements to E-Granthalaya. The user's later clarification supersedes that part of the initial scope:

**Current confirmed direction:** build a new, standalone Library Management System. Do not modify, maintain, assess, upgrade or integrate with the existing E-Granthalaya system. E-Granthalaya is relevant only as the context/source of the existing catalogue and QR data.

See [Standalone Scope Confirmation](2026-12-24_standalone-scope-confirmation_HANDOFF.md) for the authoritative current instruction.

## Prior work located
The user's ChatGPT Library contains:
- `E - Granthalaya  Clean data with QR  .xlsx` — original input workbook.
- `E_Granthalaya_with_Row_QR.xlsx` — completed workbook with row QR codes.
- `E_Granthalaya_QR_Part_1_of_4.xlsx` through `E_Granthalaya_QR_Part_4_of_4.xlsx` — four split workbooks.
- `E_Granthalaya_QR_Codes.zip` — QR image archive.
- `E_Granthalaya_QR_Manifest.csv` — QR generation/validation manifest.

These are in the ChatGPT Library root. They have not yet been copied into the GitHub repository.

## Recorded QR generation facts
- Worksheet: `Sheet1`.
- 19,045 records processed; prior completion record reports 19,045 QR images generated and verified.
- QR output in column Z.
- Payload uses columns A–Y in original order, including blank cells; header excluded; no truncation.
- UTF-8, standard QR Code Model 2, black-on-white, quiet zone; error correction selected for payload size.
- Four split workbooks retain header and QR column Z.
- Compatibility intent covered older and newer QR-capable scanners; 1D-only scanners cannot read QR codes.

## Design implications and cautions
- Existing QR payload is the full A–Y row data. It is not a confirmed URL or compact application identifier.
- Before implementation, inspect and decode representative QR codes and compare payloads with source rows.
- Identify the authoritative unique accession/item key and distinguish a bibliographic title from each physical copy.
- Decide how the new application will resolve current QR scans to an item record while preserving compatibility with existing labels.
- Do not regenerate or replace labels without an explicit compatibility plan.

## Current scope
The new Library Management System is standalone. Existing Excel and QR assets are input data for the new application. The existing E-Granthalaya software is not part of the work.
