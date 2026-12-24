# Master Context — Library Management System

## Project status
**ACTIVE — requirements discovery and system design as of 24 December 2026.**

## Confirmed objectives
The user has explicitly confirmed that this project will:
1. Build a **new Library Management System application**.
2. Improve the **existing E-Granthalaya system/workflows**.
3. Use the existing Excel library data and QR codes created in the earlier conversation as the starting data asset.

The project folder is `projects/library-management-system/`.

## Confirmed source assets in ChatGPT Library
The prior QR-code work has been located. These files are stored in the user's ChatGPT Library root, not yet in this GitHub repository:

| Asset | File |
|---|---|
| Original input workbook | `E - Granthalaya  Clean data with QR  .xlsx` |
| Full workbook with row QR codes | `E_Granthalaya_with_Row_QR.xlsx` |
| Split workbook 1 | `E_Granthalaya_QR_Part_1_of_4.xlsx` |
| Split workbook 2 | `E_Granthalaya_QR_Part_2_of_4.xlsx` |
| Split workbook 3 | `E_Granthalaya_QR_Part_3_of_4.xlsx` |
| Split workbook 4 | `E_Granthalaya_QR_Part_4_of_4.xlsx` |
| QR image archive | `E_Granthalaya_QR_Codes.zip` |
| QR manifest | `E_Granthalaya_QR_Manifest.csv` |

Preserve these files unchanged. Use copies for inspection, conversion and development. Do not assume they have been committed to GitHub.

## Confirmed workbook and QR preparation facts
Prior task record:
- Worksheet: `Sheet1`.
- Approximately 19,045 records were processed.
- QR images were generated and the earlier completion record reports 19,045 verified QR images.
- QR output column: Z.
- QR payload: columns A–Y, original order, including blank cells; header row excluded. No intentional truncation.
- Encoding and appearance: UTF-8; standard QR Code Model 2; black on white; quiet zone maintained; error correction selected for payload size/readability.
- Four split workbooks were produced, each retaining the header and QR column Z.
- The compatibility objective was QR scanning on older and newer scanners. A 1D-only barcode scanner cannot read QR codes; test the actual scanners before deployment.
- The manifest records source sheet row, serial number, accession number, QR PNG filename, payload UTF-8 byte count, QR version and error-correction level.

Important design qualification:
The QR currently contains the row's A–Y data. It is **not** confirmed to contain a URL, API endpoint or compact permanent application identifier. Do not silently redesign or regenerate labels. First inspect and decode sample QR codes, compare them to their source rows, and decide how existing printed labels will be supported by the application.

## Two connected workstreams
### A. New Library Management System application
Design and build an application around the existing library records and QR labels. Candidate modules to validate with the user include catalogue/item search, item details, accession tracking, member management, issue/return, renewals, reservations, fines, inventory/stock verification and reporting. These are candidate capabilities, not yet approved requirements.

### B. E-Granthalaya improvement
Assess the existing E-Granthalaya deployment, version, modules, configuration, customisations, user workflows, data quality and pain points. Identify improvements and determine what can be achieved through supported configuration, export/import, APIs or authorised changes.

## Architectural decision — UNDECIDED (confirmed status)
On 24 December 2026, the user selected **“undecided”** when asked how the new application should relate to E-Granthalaya. The additional-details field was left blank. This is the confirmed current status; it does not approve any architecture.

The alternatives to assess are:
- **Replacement:** the new application eventually replaces E-Granthalaya.
- **Companion / parallel operation:** the new application operates alongside E-Granthalaya.
- **Integration:** the two systems exchange or share data through supported interfaces.
- **Staged migration:** operations and data move in controlled phases.

Do not rank or choose an option before assessing the existing deployment, institutional needs, constraints, data quality, operational risks and available interfaces. Present evidence-based trade-offs and a recommendation when sufficient information is available, then obtain the user's decision.

Do not assume access to source code, database, APIs, export/import functions or production modification rights. Verify each capability with the system owner or documentation.

## Priority validation tasks for existing data
1. Inspect the original workbook and all four split workbooks.
2. Confirm actual record counts, column headers, data types, blanks, duplicate records and duplicate accession numbers.
3. Confirm whether accession number is unique and stable for each physical copy; distinguish bibliographic title records from individual item/copy records.
4. Decode a representative QR sample and compare each decoded payload with the corresponding A–Y source cells, preserving original order and blank values.
5. Reconcile the QR manifest with the archive and workbook: image coverage, missing images, duplicate filenames, row mapping, QR versions and error correction.
6. Decide whether the current full-row QR payload can be supported as-is or whether the application should resolve it to a stable internal item ID. Maintain backward compatibility with existing printed labels wherever feasible.
7. Establish a repeatable, auditable import process with dry-run, validation report, duplicate handling and rollback.

## Requirements — OPEN
- Library/institution name, type, number of branches and operational scale.
- Current E-Granthalaya version, deployment/hosting, enabled modules, configuration and customisations.
- Main problems and desired improvements in E-Granthalaya.
- Architecture relationship: **currently undecided**; assess the options before recommending one.
- Roles and permissions (librarian, staff, member, administrator, etc.).
- Required workflows and reports.
- Data ownership, classification/cataloguing standards, item/member identifiers.
- Scanner models, camera/mobile scanning needs, label sizes and printers.
- Technology stack, hosting, integrations and deployment constraints.
- Privacy, security, audit trail, backup, recovery, maintenance and support.
- Timeline, budget, deliverables and acceptance criteria.

## Operating rules
- Keep this project isolated from other CLICKER projects.
- Preserve source files and original QR assets unchanged.
- Separate `sources/original/`, `data/working/`, `data/validated/` and `outputs/` as needed.
- Do not invent records, users, transactions, system configuration or requirements.
- Label statements CONFIRMED, PROVISIONAL, OPEN, ASSUMPTION or SUPERSEDED.
- Do not treat spreadsheet row number as a permanent identifier without validation.
- Do not alter existing QR payloads or printed labels without an explicit, tested migration/compatibility plan.
- Do not make production changes or bulk imports without explicit scope, backup, verification and rollback arrangements.
- Update this context and README as decisions are confirmed.

## Next steps
1. Inspect the source workbook, generated workbook, four parts, ZIP archive and manifest.
2. Confirm library/institution type and the primary user problem the application must solve.
3. Document the current E-Granthalaya version/deployment and the specific workflows needing improvement.
4. Assess the replacement, companion/parallel, integration and staged-migration options using verified constraints; do not presume a preferred option.
5. Produce a data dictionary and initial requirements document before implementation.
