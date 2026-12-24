# Handoff — QR Labels Not Printed or Attached

**Date:** 24 December 2026  
**Project:** Standalone Library Management System  
**Status:** CONFIRMED

## User response
The user confirmed: **No QR codes have been printed or attached to physical books.**

## Implications for implementation
- No current physical QR labels need to be preserved or kept operational.
- The old QR-enabled workbook, QR image ZIP and QR manifest are historical preparation artifacts, not a deployed label set.
- The ZIP/manifest alignment issue found during the preliminary audit is documented, but does not block the new application.
- The new LMS can define a clean, permanent QR payload tied to its physical-copy identifier.
- The final payload format remains open until the database ID strategy and scanner workflows are confirmed.
- Prefer a stable compact identifier independent of a temporary free hosting domain unless the chosen scanning workflow specifically requires a URL.
- Do not regenerate the final QR batch or print labels before the copy-ID design and sample scanning tests are approved.

## Next technical decisions
1. Confirm intended scanners: USB QR reader, mobile/tablet camera, or both.
2. Define permanent physical-copy IDs in the new database.
3. Choose and test the QR payload format.
4. Generate a small sample batch, scan on target devices, and verify exact record lookup.
5. Generate the full label batch only after passing the sample test.

This handoff supplements the preliminary data audit and is now the controlling note for physical QR deployment status.
