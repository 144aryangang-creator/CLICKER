# Master Context — Library Management System

## Project status
**ACTIVE — discovery and requirements definition as of 24 December 2026.**

## Confirmed facts and objectives
- The user requested a new CLICKER project named **Library Management System**.
- The user confirmed two connected objectives:
  1. Develop a new Library Management System application.
  2. Improve an existing E-Granthalaya system.
- The project has its own folder: `projects/library-management-system/`.

## Key architectural question — OPEN
The relationship between the new application and E-Granthalaya has not yet been decided. Possibilities include:
- A new application that eventually replaces E-Granthalaya.
- A new application that operates alongside E-Granthalaya.
- A companion application that integrates with E-Granthalaya.
- A staged migration, with existing E-Granthalaya workflows improved during transition.

These are options for discussion, not approved designs. Do not assume APIs, database access, export/import capability, source-code availability, or permission to modify the existing deployment. Confirm the target operating model and inspect the existing system before proposing an architecture.

## Provisional context requiring confirmation
A previous conversation involved an Excel workbook named `E - Granthalaya Clean data with QR`, with a request to:
- Generate a scannable QR code for each row using that row's data.
- Aim for compatibility with both older and newer scanners.
- Split the resulting workbook into four separate Excel files.

This may relate to the library project, but the exact source workbook, its present status, the data schema and whether the QR format is an approved requirement remain OPEN. Locate and inspect original files before using them as authoritative project data.

## Scope and requirements — OPEN
1. Library/institution type, location and number of branches.
2. Current E-Granthalaya version, hosting/deployment, enabled modules, configuration and customisations.
3. The specific E-Granthalaya pain points and existing workflows to improve.
4. Whether the new application replaces, complements, integrates with or migrates from E-Granthalaya.
5. Users, roles and permissions (for example, librarian, staff, member and administrator).
6. Required workflows: cataloguing, membership, issue/return, renewals, reservations, fines, inventory, acquisition, serials and reporting, as applicable.
7. Existing catalogue/member/transaction data, exports, schemas, quality and migration constraints.
8. Classification/cataloguing standards and unique item/member identifiers.
9. Barcode/QR payload, scanner/device compatibility, label dimensions and printing process.
10. Technology stack, hosting, APIs/integrations and deployment constraints.
11. Privacy, access control, audit trail, backup, recovery and operational support.
12. Deliverables, budget/timeline constraints and acceptance criteria.

These are open discovery topics, not approved requirements.

## Initial operating decisions
- Keep this project isolated from other projects in CLICKER.
- Preserve original files unchanged; separate original, working, validated and output data.
- Do not invent library records, users, transactions, software configuration or requirements.
- Mark information as CONFIRMED, PROVISIONAL, OPEN, ASSUMPTION or SUPERSEDED in accordance with repository-wide rules.
- Assess the existing E-Granthalaya system before recommending changes or a replacement.
- Do not make live-system changes or migrate records without explicit scope, backup and verification arrangements.
- Update this file and the project README as user-approved decisions are made.

## Next steps
1. Confirm whether the new application is intended to replace E-Granthalaya or work alongside it.
2. Document current E-Granthalaya version/deployment and the top issues to improve.
3. Confirm whether the earlier E-Granthalaya QR workbook belongs to this project; inspect source files if so.
4. Collect workflow details, existing system documentation and sample exports.
5. Convert confirmed needs into a requirements list before selecting an implementation approach.
