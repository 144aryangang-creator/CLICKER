# Library Management System

**Project status: ACTIVE — discovery and requirements definition.**

## Confirmed project objective
The project has two connected goals:
1. Develop a **new Library Management System application**.
2. **Improve the existing E-Granthalaya system** and its workflows.

Both goals are in scope. The technical relationship between the new application and E-Granthalaya is still OPEN: the new application may replace E-Granthalaya, work alongside it, integrate with it, or serve as a staged migration. Do not select an architecture until the user confirms the intended operating model and the existing system is assessed.

## Current confirmed information
- The project is maintained separately in CLICKER.
- The user wants a new library management application.
- The user also wants improvement of an existing E-Granthalaya system.

## Related prior work — relationship still PROVISIONAL
A previous conversation involved an `E - Granthalaya Clean data with QR` Excel workbook, row-wise scannable QR codes intended to work with older and newer scanners, and splitting the workbook into four parts. It is plausible that this work relates to the present project, but the exact workbook, its current status, and whether its QR design is an approved requirement have not been confirmed. Locate and inspect the original files before relying on them.

## Current discovery focus
- Document the existing E-Granthalaya deployment, version, configuration, modules and customisations.
- Identify current pain points and which existing workflows need improvement.
- Define the requirements for the new application.
- Decide whether the new application replaces, complements, integrates with, or migrates from E-Granthalaya.
- Inventory catalogue, member, circulation and other data; assess export formats and data quality.
- Confirm identifiers, barcode/QR requirements, scanner compatibility, labels and printing.
- Establish user roles, permissions, integrations, hosting, security, audit, backup and recovery needs.
- Define implementation constraints, deliverables and acceptance criteria.

These are discovery topics, not all confirmed requirements.

## Key project files
- [Master Context](MASTER_CONTEXT.md) — confirmed facts, open questions and project decisions.
- [Initialization Handoff](chats/2026-12-24_project-initialization_HANDOFF.md) — project setup and latest scope clarification.

## Working rules
Do not assume the new application is a replacement or that E-Granthalaya can be modified through a supported interface. Inspect the existing system and its data first. Keep source records unchanged, separate original/working/validated/output data, and distinguish confirmed requirements from proposals.
