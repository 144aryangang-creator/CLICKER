# Handoff — Dual QR Scanner Requirement

**Date:** 24 December 2026  
**Project:** Standalone Library Management System  
**Status:** Device requirement confirmed; detailed implementation still to be tested.

## User-confirmed requirement
Staff will scan the new LMS's QR labels using **both mobile camera and USB QR scanner**.

## Proposed implementation
- Mobile: in-app browser camera scanning (rear camera where available), with explicit permission and camera stop/cleanup.
- USB: QR-capable scanner in USB HID keyboard-emulation mode, typing the decoded value into a dedicated focused scan field.
- Both paths feed the same token-validation and copy-lookup function.

Browser camera access requires a secure context (normally HTTPS) and user permission:
https://developer.mozilla.org/en-US/docs/Web/API/MediaDevices/getUserMedia

## Proposed QR token
Candidate format: `LMS1-<UUIDv4>`. It is not approved/final yet.

Reasons:
- One compact, ASCII token for both scan paths.
- Independent of hosting provider and domain.
- Does not expose book metadata or member information.
- Stored against the physical-copy record in the new database.
- Has a version prefix to allow future format changes.

Keep the database's internal ID separate from the printed token. Store the catalogue's accession number as a business/reference field after validation.

## No existing labels to preserve
The user separately confirmed that no QR labels have been printed or attached. We can create new app-native labels. Do not regenerate final labels until database item IDs and sample tests are approved.

## Hardware checks still required
- Exact USB reader model and QR capability.
- Confirm USB HID keyboard mode.
- Confirm whether it can append Enter/CR or Tab.
- Test target phone(s), mobile browser(s), and actual USB scanner(s).

## Acceptance gate
Test a small batch on both scan paths and verify each one resolves to the same physical-copy record. Only then generate the complete batch.
