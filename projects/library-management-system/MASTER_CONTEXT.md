# Master Context — Library Management System

## Project status
**ACTIVE — requirements discovery and system design as of 24 December 2026.**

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
- The compatibility objective was QR scanning on older and newer QR-capable scanners. A 1D-only barcode scanner cannot read QR codes; test the actual scanners before deployment.
- The manifest records source sheet row, serial number, accession number, QR PNG filename, payload UTF-8 byte count, QR version and error-correction level.

Important design qualification:
The QR currently contains the row's A–Y data. It is **not** confirmed to contain a URL, API endpoint or compact permanent application identifier. Do not silently redesign or regenerate labels. First inspect and decode sample QR codes, compare them to their source rows, and decide how existing printed labels will be supported by the new application.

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
- Technology stack, hosting, offline/online needs and deployment constraints.
- Privacy, security, audit trail, backup, recovery, maintenance and support.
- Timeline, budget, deliverables and acceptance criteria.

## Operating rules
- Keep this project isolated from other CLICKER projects.
- Preserve source files and original QR assets unchanged.
- Separate `sources/original/`, `data/working/`, `data/validated/` and `outputs/` as needed.
- Do not invent records, users, transactions or requirements.
- Label statements CONFIRMED, PROVISIONAL, OPEN, ASSUMPTION or SUPERSEDED.
- Do not treat spreadsheet row number as a permanent identifier without validation.
- Do not alter existing QR payloads or printed labels without an explicit, tested compatibility plan.
- Do not modify, maintain, assess or integrate with the existing E-Granthalaya system.
- Do not perform bulk import into the new app without an agreed data mapping, validation, backup and rollback plan.
- Update this context and README as decisions are confirmed.

## Next steps
1. Inspect the original workbook, completed workbook, four parts, QR archive and manifest.
2. Produce a data dictionary and data-quality report.
3. Confirm the library/institution type, user roles and essential day-to-day workflows.
4. Draft functional and non-functional requirements for the new standalone application.
5. Recommend a technology stack and deployment design for the new application.
6. Build and test the new application using validated copies of the existing catalogue and QR assets.
