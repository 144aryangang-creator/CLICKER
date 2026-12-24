# QR and Scanner Design — Offline LMS

**Status:** Both scanner types and offline operation confirmed; host-first rollout confirmed.  
**Proposed token:** `LMS1-<UUIDv4>` (not yet approved).

## Confirmed requirements
- Staff scan with mobile camera and USB QR scanner.
- The complete LMS must work without internet.
- No QR labels have been printed or attached; the new application can issue its own tokens.

## One shared lookup flow

`camera or USB input → token validation → local database lookup → physical-copy details`

Scanning by itself does not issue or return a book and does not bypass staff login.

## Proposed token
`LMS1-<UUIDv4>`

Each physical copy receives one random token, stored in the local database. The printed value contains no member data, title/author details or web address. It remains valid if the local host name or network layout changes.

The database's internal primary key and the catalogue accession number remain separate fields.

## USB QR scanner
- Must be a QR-capable 2D reader (not only a 1D barcode reader).
- Prefer USB HID keyboard mode.
- The LMS scan field receives the characters typed by the scanner.
- Check whether the actual reader appends Enter/CR or Tab.
- USB scanning requires no internet and does not use the mobile camera feature.

## Mobile camera — completely offline constraint
Browser camera access through `navigator.mediaDevices.getUserMedia()` requires a secure context (normally HTTPS or localhost) and user permission. MDN: https://developer.mozilla.org/en-US/docs/Web/API/MediaDevices/getUserMedia

When a phone accesses a local server using a plain HTTP LAN IP address, such as `http://192.168.x.x`, browser camera permission is not automatically available.

Potential offline solutions:
1. **Local HTTPS with trusted local CA:** the library host serves HTTPS over the LAN. Install/trust the local CA certificate on authorised phones, and test the exact Android/iOS/browser combinations.
2. **Native offline camera scanner:** an installed phone app bundles its QR decoder locally and sends the token to the LMS over the library LAN.

Do not require a public domain, public certificate service, cloud API or model download at runtime. Choose between these approaches after the user confirms device types and after a small proof-of-concept.

## Local system security
- All token lookup happens against the local database.
- The QR token is an identifier, not an authentication credential.
- Require a signed-in staff account for sensitive copy/member details and circulation actions.
- No scan should change loan status by itself.
- Log every issue, return and renewal with staff ID and timestamp.
- Do not expose the local app publicly or configure router port forwarding.

## Sample acceptance test
1. Create 5–10 fake/test copy records and random tokens.
2. Generate a small sample of QR labels.
3. Scan all labels using the mobile camera while internet/WAN is disconnected.
4. Scan the same labels using the actual USB reader, also with internet/WAN disconnected.
5. Confirm both methods resolve to the same correct copy record.
6. Test unknown, malformed and repeated scans.
7. Only generate the full label batch after both paths pass.

## Open hardware details
- USB reader manufacturer/model and confirmation of QR + USB HID mode.
- Whether the reader appends Enter/CR/Tab.
- Phone OS (Android/iOS), device model if known, and preferred browser.
- Host computer OS/specifications.
- Future number of LAN-connected clients.


## Confirmed rollout
The first deployment is on one main library computer. Additional staff computers and phones will be introduced later over local Wi-Fi/LAN. The backend must accept local network clients in the later phase, while the database remains only on the host computer. The initial host-only deployment must not be designed in a way that prevents later LAN expansion.
