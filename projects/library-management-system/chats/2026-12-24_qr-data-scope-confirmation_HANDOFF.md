# 2026-12-24 — QR Data and E-Granthalaya Scope Confirmation

## Confirmed project direction
The user clarified that the Library Management System project is to:
- Build a new Library Management System application.
- Improve an existing E-Granthalaya system.
- Use the Excel library records and QR codes generated in the earlier workbook task as the starting data asset.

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

## Still open
- Library type, institution and branches.
- Current E-Granthalaya version, hosting/deployment, modules, configuration and customisations.
- Pain points and desired E-Granthalaya improvements.
- Whether the new app replaces, complements, integrates with or stages migration from E-Granthalaya.
- Users, roles, workflows, reports, scanner models, hosting, integrations, security and deployment.
- Data quality, duplicate accession values and exact item identity rules.

## Next steps
1. Inspect all located workbooks, archive and manifest.
2. Build a data dictionary and data-quality report.
3. Document the current E-Granthalaya deployment and problem areas.
4. Confirm the target operating model.
5. Draft requirements and acceptance criteria before choosing architecture or implementation stack.

## Editing rules
Preserve original files, existing QR payloads and user-confirmed constraints. Separate confirmed facts from proposals. Do not make production changes or bulk imports without explicit approval, backup and validation.
