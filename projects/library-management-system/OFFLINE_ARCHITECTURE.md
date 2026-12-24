# Offline Architecture — Standalone Library Management System

**Status:** OFFLINE OPERATION CONFIRMED BY USER.  
**Topology:** CONFIRMED ROLLOUT — one main host computer first; add other computers and phones later over local Wi-Fi/LAN.  
**Target operating cost:** ₹0 recurring software, hosting or internet-service dependency.

## 1. Non-negotiable runtime rule

The LMS must work with the library's internet connection disconnected. Normal use must not require:
- cloud hosting or cloud database;
- a public website, paid domain or external DNS;
- online authentication, OAuth or social login;
- external APIs, analytics, telemetry or error-reporting services;
- Google Fonts, CDN-hosted scripts, externally loaded images or CSS;
- internet access for QR decoding, search, issue/return, reporting or backups.

All required application code, libraries, styles, icons, QR decoding assets and data must be stored locally and served from the library's own equipment.

Development tools/dependencies may need to be downloaded while preparing the installation package. The deployed application must not need internet access at runtime. If the user's build computer itself must never connect to the internet even during setup, we will prepare an offline installation media bundle.

## 2. Proposed local deployment model

**Confirmed rollout: one local host computer first + LAN clients added later.**

- One library-owned desktop/laptop acts as the local server.
- The database is stored on that host's local disk.
- The application backend runs on the host and is the only component that opens the database file.
- Other staff computers and phones connect to the host over the local network only.
- A Wi-Fi router/access point may be used without an internet/WAN connection; it provides local connectivity, not internet.
- In the first rollout, staff operate the LMS on the host computer itself. Later, enable access for authorised LAN clients without changing the database location.

The database file must not be put on a shared Windows/network folder and opened directly by multiple clients. All clients must use the local application API so transactions, permissions and backups are controlled centrally.

## 3. Provisional free/open-source software stack

| Layer | Candidate | Runtime role |
|---|---|---|
| Interface | React + TypeScript, compiled to static files | UI served from the local host |
| Backend | Python + FastAPI | Local API and business rules |
| Database | SQLite | Local database file on host's disk |
| QR decoding | Open-source decoder bundled locally | No network requests |
| USB scanner | USB HID keyboard input | Types token into scan field |
| Mobile camera | Browser camera on locally trusted HTTPS page, or a local native app if needed | Scans token offline |
| Local network | Existing Wi-Fi router/access point or Ethernet switch | Connects approved local devices only |
| Backups | SQLite exports/copies to removable drive | Offline backup/recovery |

This is a proposed stack, not yet implemented. It is chosen for a small-to-medium library application and portability. Reassess SQLite concurrency and host performance after learning the number of staff and devices. If multiple simultaneous writers require more capacity, evaluate a local PostgreSQL server; it would still be free/open source and run on the library host.

## 4. Offline mobile camera requirement — security detail

The browser camera API `getUserMedia()` works only in a secure context, usually HTTPS or localhost, and the user must grant camera permission. MDN reference:
https://developer.mozilla.org/en-US/docs/Web/API/MediaDevices/getUserMedia

For a phone opening the LMS at a local IP such as `http://192.168.x.x`, the page is not automatically a secure context. To support mobile camera scanning without internet, we must choose and test one of these approaches:

**Option A — Local HTTPS on the library LAN (preferred candidate):**
- The local host serves the LMS over HTTPS using a local certificate authority/certificate.
- The local host name is resolved only within the library LAN.
- The trusted local CA certificate is installed on each authorised phone as required by its OS/browser.
- The browser can then request camera permission without any public domain or internet connection.
- Test on actual Android/iOS devices and supported browsers; do not assume all device trust settings behave identically.

**Option B — Small native offline scanning app:**
- A locally installed phone app uses its built-in camera and an embedded/offline QR decoder.
- It sends the decoded token to the local LMS host over the local Wi-Fi.
- The app and decoder must not require cloud model downloads or online services.
- Choose this if local HTTPS trust setup is too difficult on target phones.

We will decide only after identifying the actual phone OS/browser and running a small offline camera proof-of-concept. The USB scanner does not use the browser camera API; a QR-capable USB HID reader types the text token into the focused LMS field.

## 5. Offline QR token

Proposed candidate token remains `LMS1-<UUIDv4>`, pending approval and sample tests.
- One random token per physical copy.
- The database stores the token against the physical-copy record.
- Token does not contain member information, book metadata or a hosting URL.
- Token lookup happens against the local database.
- A website/domain change is irrelevant because the QR carries an identifier, not an online URL.

## 6. Security model

- Staff login and role checks are local to the LMS.
- The host should use a dedicated OS user/account with a strong password and disk access restrictions.
- Only the LMS backend accesses the database file.
- Restrict host firewall rules to the required local network interface/ports and authorised devices.
- Do not expose the service on the public internet or configure router port-forwarding.
- Use unique staff accounts; do not share administrator credentials.
- Record circulation actions with staff ID and timestamps.
- Back up to removable storage; keep at least one copy disconnected from the host.
- If member data is sensitive, establish access, retention and backup protections before real data is imported.

## 7. Backups, upgrades and recovery

- Provide an in-app/manual database backup action and a documented scheduled backup routine.
- Backup files remain on local removable media or another approved local device; no cloud backup.
- Test restore on a separate copy before release.
- Keep the application installer, runtime dependencies and versioned upgrade package on USB media.
- Provide data export in a portable format such as CSV/SQLite backup.
- Do not update packages or application code automatically from the internet.

## 8. Offline acceptance tests

Before release, disconnect the host router's WAN/internet connection and verify:
1. Start the server and open the LMS from each authorised local device.
2. Sign in and use all required workflows.
3. Search Hindi and English catalogue data.
4. Scan a sample QR using a USB scanner.
5. Scan a sample QR using the mobile camera.
6. Issue, return and renew a test copy.
7. Close and restart the app; verify records persist.
8. Create a local backup, restore to a test copy and confirm transaction consistency.
9. Confirm the application makes no external network requests while being used.
10. Verify blocked external connectivity does not break fonts, images, scripts, scanning or reports.

## 9. Confirmed rollout and remaining open details

The user selected the staged host-first rollout:
1. Install and validate the LMS on one main library computer.
2. Keep the host/backend/database design LAN-ready from the beginning.
3. Add other staff computers and phones later over the local Wi-Fi/LAN, with the WAN/internet disconnected.

Still open:
- Host operating system and hardware specifications.
- Number and types of additional devices expected later.
- Phone OS/browser for local HTTPS or native camera scanning.
- Local router/access point availability and network configuration.

Do not bind the architecture to a localhost-only deployment that would block later LAN access. Keep the database on the host's local disk and let clients use the backend API.
