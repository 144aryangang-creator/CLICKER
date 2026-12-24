# Build Plan — Standalone Library Management System

**Status:** Stage 1 — preliminary source audit completed; QR asset reconciliation remains open  
**Cost target:** ₹0 recurring software/hosting cost by default  
**Scope:** New standalone app only; existing E-Granthalaya system is out of scope.

## How we will work
We will build this in small stages. Each stage will have a clear result and a check before moving forward. I will explain each action, provide commands or code when needed, and avoid asking you to perform several unfamiliar tasks at once.

## Non-negotiable cost rules
1. Use open-source/free development tools and free service tiers.
2. No paid hosting, subscriptions, paid domains, paid APIs, SMS or email services by default.
3. Do not enable pay-as-you-go, add a paid plan or incur a bill without the user's explicit approval.
4. Before creating any cloud resource, inspect the billing setting and current free quota.
5. Stay within quotas. If a quota becomes insufficient, stop and review alternatives before spending.
6. Keep the data exportable and make backups independent from the hosting provider.
7. Never store passwords, member personal data or production data exports in GitHub source control.
8. Existing electricity, internet, computer and optional scanner/printer costs are outside software/hosting cost.

## Provisional stack (not deployed)
| Layer | Candidate | Why |
|---|---|---|
| Code | TypeScript | One language across frontend and backend |
| Frontend | React + Vite | Free/open-source browser interface |
| Static hosting | Cloudflare Pages Free | Free pages.dev web address; static application hosting |
| Backend | Cloudflare Workers Free | Serverless API, no server to maintain |
| Database | Cloudflare D1 | Managed SQLite database; likely adequate for the initial catalogue size |
| Version control | GitHub | Track code changes and preserve project history |
| Local tools | Node.js, Git, Visual Studio Code | Free development environment |
| Uploaded files | None at first | Avoid extra infrastructure until file storage is required |

Cloudflare free quotas checked 24 December 2026:
- Workers Free: 100,000 requests/day and 10 ms CPU time per request.
- D1 Workers Free: 5 GB total storage, 5 million rows read/day and 100,000 rows written/day.
- Pages has free static hosting/build quotas.

Official quota references:
- https://developers.cloudflare.com/workers/platform/limits/
- https://developers.cloudflare.com/d1/platform/pricing/
- https://developers.cloudflare.com/pages/platform/limits/

These quotas can change and do not constitute a lifetime guarantee. Recheck them before deployment. Keep billing disabled unless a paid feature is explicitly approved. We may choose a different free stack if requirements or account limits make this unsuitable.

## Stages

### Stage 1 — Source data audit (CURRENT)
**Goal:** Understand exactly what the existing Excel and QR assets contain.

Preliminary findings are recorded in DATA_AUDIT_PRELIMINARY.md:
- 19,045 catalogue records in one worksheet with 26 columns (A–Z).
- Serial No. and Accession Number are populated and unique in the inspected original workbook.
- 548 repeated ISBN + Title combinations make it important to separate titles from physical-copy records.
- Hindi and English data must both be preserved.
- The completed workbook contains 19,045 embedded QR pictures; four samples matched their corresponding source rows.
- The separate QR ZIP and manifest appear to include a header QR and omit catalogue serial 19,045. Do not use them as an authoritative mapping until reconciled.

Remaining tasks:
- Reconcile the four split workbooks and QR assets.
- User confirmed no QR labels have been printed or attached. Existing QR files are not deployed labels.
- Define a permanent physical-copy ID and new app-native QR payload; no backwards compatibility with a printed set is required.
- Complete the data dictionary and import exception report.
- Generate final QR labels only after the database design and scanning tests pass.

**Deliverable:** Final validated source-data profile. No live import yet.

### Stage 2 — Requirements and workflows
**Goal:** Decide what the new system must do.

Tasks:
- Confirm library type, size, number of branches and users.
- Define staff/admin/member roles.
- Confirm catalogue search, member registration, issue, return, renewal, reservations, overdue/fine rules, inventory and reports.
- Confirm device/scanner needs, internet availability and offline requirements.
- Separate mandatory launch features from later enhancements.

**Deliverable:** User-approved requirements and workflow checklist.

### Stage 3 — Application and database design
**Goal:** Design the app before writing production features.

Tasks:
- Define entities for titles, physical copies, members, user accounts, loans, renewals, reservations and audit events as required.
- Define keys and constraints; use stable IDs rather than spreadsheet row numbers.
- Define the new app-native QR token strategy. Proposed format is LMS1-<UUIDv4>, pending approval and hardware tests.
- Implement mobile camera scanning and USB HID keyboard input as separate adapters feeding one shared copy-token resolver.
- Confirm HTTPS camera permission and actual device behavior.
- Define permissions, session security, data retention and backups.
- Confirm the free hosting/database provider and its limitations.

**Deliverable:** Database schema, application architecture and screen map.

### Stage 4 — Local development setup
**Goal:** Run the blank application on the user's computer at no cost.

Tasks:
- Install or verify Node.js, Git and Visual Studio Code.
- Create a project folder/repository structure.
- Create the React frontend and Workers API.
- Create the D1 schema locally.
- Add a simple health check and first page.

**Deliverable:** App runs locally; no cloud deployment or payment details needed.

### Stage 5 — Minimum usable library features
**Goal:** Build the smallest end-to-end working application.

Build and test in order:
1. Secure staff/admin sign-in and roles.
2. Catalogue list, search and item details.
3. QR scanning and item lookup using new app-generated labels; support mobile camera and USB QR scanner.
4. Member registration and member lookup.
5. Issue and return transactions.
6. Due dates and renewals.
7. Inventory status and basic reports.

Reservations, fines, public catalogue, notifications and other extras are included only if confirmed in Stage 2.

**Deliverable:** A working local MVP with test data.

### Stage 6 — Data import and reconciliation
**Goal:** Import the cleaned catalogue safely.

Tasks:
- Create a repeatable import file and mapping.
- Test import on a disposable database.
- Report duplicates, missing identifiers and rejected rows.
- Reconcile imported totals against the source workbook.
- Verify the newly designed QR labels open the correct physical-copy records from both the mobile camera and the USB scanner.
- Take and test a backup before any real data import.

**Deliverable:** Signed-off import report and validated initial database.

### Stage 7 — Free online deployment
**Goal:** Make the application reachable through a free web address.

Tasks:
- Confirm free-tier account eligibility and billing controls.
- Deploy static frontend to Pages.
- Deploy API to Workers.
- Create and bind D1 production database.
- Configure secrets, allowed origins, user authentication and HTTPS.
- Test from the actual staff devices.
- Set alerts/usage checks and an exit plan for provider quota changes.

**Deliverable:** Live application on its free provider subdomain, within documented limits.

### Stage 8 — Security, backup and acceptance
**Goal:** Ensure the system is safe and maintainable.

Tasks:
- Test access controls and role restrictions.
- Check input validation, session expiry, audit history and error handling.
- Create independent database exports and test restore.
- Test QR scan compatibility on both mobile camera and USB HID scanner, issue/return accuracy, concurrent use and recovery.
- Document administrator instructions and a simple staff guide.

**Deliverable:** Release checklist, backup/restore procedure and user guide.

## Current status and immediate next action
We are at **Stage 1 — Source data audit**. A preliminary structural profile is complete. The important remaining issue is reconciling the QR ZIP/manifest against the completed workbook's embedded QR pictures and determining which QR labels are actually in use.

We will not create cloud accounts or deploy infrastructure until the data model and basic operating requirements are understood.
