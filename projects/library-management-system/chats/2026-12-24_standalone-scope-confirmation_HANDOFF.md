# Handoff — Standalone Library Management System Scope

**Date:** 24 December 2026  
**Project:** Library Management System  
**Status:** CONFIRMED

## User clarification
The user stated:

> we do not have to do anything with the existing system instead create a new library mgt system.

## Confirmed decision
Create a **new, standalone Library Management System**.

Use the existing library catalogue Excel workbook and previously generated QR codes as the starting data assets. The existing E-Granthalaya system is not part of the implementation work.

## Explicit exclusions
Do not:
- modify, upgrade, maintain or troubleshoot E-Granthalaya;
- assess its software version, hosting, modules or configuration;
- build an integration or data exchange with it;
- plan a parallel operating model, replacement or migration of that system.

E-Granthalaya is only the context/provenance of the supplied data files. The new LMS must operate independently.

## What remains to be designed
- New application's features and user workflows.
- User roles and permissions.
- Catalogue, title and physical-copy data model.
- QR scanning and backward compatibility with the existing labels.
- Initial Excel/QR import and data-quality validation.
- New application's database, technology stack, hosting and deployment.
- Security, audit history, backup and recovery.
- Reports, acceptance tests and rollout.

## Next actions
1. Inspect and validate the source Excel workbooks, QR archive and manifest.
2. Build a data dictionary and identify the stable item/accession identifiers.
3. Confirm the library's operational needs and essential workflows.
4. Draft requirements and design the new standalone application.
5. Implement and test using copies of the validated source assets.

This handoff supersedes earlier project notes that included improvement, integration, parallel operation or migration work involving E-Granthalaya.
