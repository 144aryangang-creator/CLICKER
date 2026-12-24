# QR and Scanner Design — Proposed

**Status:** Scan-device requirement CONFIRMED; payload and implementation details PROPOSED / OPEN.  
**Project:** Standalone Library Management System

## Confirmed user requirement
Library staff must be able to scan book QR codes with both:
1. A mobile phone/tablet camera.
2. A USB QR scanner connected to a computer.

No QR labels have been printed or attached. The new LMS is free to issue its own QR identifiers.

## Proposed common scan flow

Both devices must deliver the same decoded text to one shared application function:

`decode input → validate LMS token → find physical copy → check user permission → display item → allow the selected operation`

### Mobile camera path
- Staff opens the LMS scan screen on the mobile browser.
- Staff explicitly presses Start Camera and grants camera permission.
- The app requests the rear camera where supported.
- A QR decoder reads the QR text in the browser and sends it into the common token parser.
- Stop the camera after a successful scan, page exit or user cancellation.
- Camera access requires a secure context (normally HTTPS) and user permission. Local development can use localhost. See MDN: https://developer.mozilla.org/en-US/docs/Web/API/MediaDevices/getUserMedia.

### USB scanner path
- The scanner must support 2D QR codes (not merely 1D barcodes).
- Prefer USB HID keyboard-emulation mode if supported by the selected reader.
- The LMS presents a dedicated scan input that can be focused before scanning.
- The reader types the decoded token as keyboard input. If configured to send Enter/CR after each scan, the app processes the completed token immediately.
- If the scanner has no Enter suffix, we will configure a safe input completion method after testing the actual device.
- The USB scanner is not driven by the phone-camera decoder library; it is handled as keyboard input by the browser.

## Proposed QR payload (not approved yet)

Candidate format:

`LMS1-<UUIDv4>`

Example shape only (not a real item identifier):

`LMS1-550E8400-E29B-41D4-A716-446655440000`

Why this is a candidate:
- Shorter and more reliable than putting all Excel columns into the QR.
- ASCII uppercase letters, numbers and hyphens are scanner-friendly.
- The version prefix (`LMS1-`) lets the app recognise its own token format and support future versions.
- UUIDv4 supplies a random unique token. The database stores it against one physical copy.
- The token does not contain member data, catalogue details, or a web address/domain.
- If the hosting provider or application URL changes, the printed QR token still works because the new application resolves it through its own database.

The internal database primary key should remain separate from the printed QR token. The existing accession number should be stored as a unique business/reference identifier after validation; do not silently replace it.

## Security and operational rules
- QR token identifies a physical copy only; it must not grant access or bypass login.
- Require appropriate staff authentication before displaying restricted member/loan data or performing circulation actions.
- Never put personal/member information in a QR payload.
- Validate the exact prefix and token format before database lookup.
- Do not use sequential or guessable QR values.
- Keep a human-readable accession number printed alongside the QR as a manual fallback, subject to label design approval.
- Log circulation actions using the authenticated staff account; QR scanning alone is not a transaction.

## Scanner software direction
- Implement one scanner-input adapter for the phone-camera decoder and one for USB keyboard-emulation input. Both call the same `resolveCopyToken()` function.
- Do not commit to a particular browser scanning package yet. Assess license, maintenance state, device compatibility, camera lifecycle handling, and bundle size during implementation.
- Do not assume a browser scanner library supports physical USB readers: USB HID input is a separate input path.
- Test camera scanning on the actual target mobile browsers and USB reading on the actual target desktop/scanner combination.

## Acceptance test before bulk label generation
1. Create 5–10 test physical copies with fake/test data and unique tokens.
2. Generate sample QR labels.
3. Scan every sample using a mobile camera.
4. Scan every sample using the intended USB reader.
5. Confirm both paths resolve to the exact same copy record.
6. Test invalid tokens, duplicate submissions, damaged/blurred prints, and rapid consecutive scans.
7. Confirm the scanner does not double-issue/return a book when it sends repeated input.
8. Only after these tests pass, generate the full label batch from validated physical-copy records.

## Open details
- Exact USB scanner make/model and whether it supports QR + USB HID keyboard mode.
- Target mobile device(s) and browser(s).
- Whether the reader can append Enter/CR or Tab after a scan.
- Final token format approval and printed label layout.
