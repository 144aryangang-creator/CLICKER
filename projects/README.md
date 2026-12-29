# Projects Index

Each independent project belongs in its own folder under `projects/`.

## Active projects
- [Assessment of CCTNS](assessment-of-cctns/README.md) — new BPR&D–MOB assessment using Annexure I (personal particulars across IIF-I to IIF-V) and Annexure II (IIF-II motive and modus operandi); field visits to 2–3 police stations are pending. See [Form Guide](assessment-of-cctns/FORM_GUIDE.md).
- [Library Management System](library-management-system/README.md) — new, completely offline standalone library application using existing catalogue Excel data and new app-native QR labels; local host/database, no cloud runtime.
- [Multiple Agent](https://github.com/144aryangang-creator/CLICKER/tree/project/multiple-agent/projects/multiple-agent) — project to reconstruct an AI agent system; initial workspace created and requirements discovery pending.

## Paused projects
- [CAPT Website Data Collection, Data Update and Design](https://github.com/144aryangang-creator/CLICKER/tree/project/website-data-collection-design) — separate working branch; missing-data-only workbook prepared and awaiting administrative circulation and departmental responses. See the [branch registry](../governance/BRANCH_REGISTRY.md).

## Completed projects
- [MP Nagar Police Station — MOB Field Validation](mp-nagar-police-station/README.md) — administratively closed on 24 December 2026 at the user's direction. Historical unknowns and source discrepancies remain preserved in the main-branch project folder.

## Project structure standard
An established project should contain:
- `README.md` — purpose, scope, status, and navigation.
- `MASTER_CONTEXT.md` — canonical maintained context and confirmed decisions.
- `chats/` — dated handoffs for substantial sessions.
- `sources/original/` — original source material, preserved unchanged where applicable.
- `data/working/` and `data/validated/` — distinct working and validated datasets when needed.
- `outputs/`, `scripts/`, and `archive/` — only when the project needs them.

Before creating a new project folder, check whether the project already exists. Never create duplicate project folders just because a new chat starts.

## Branch awareness

The project folder visible on `main` is not necessarily the latest copy of every project. Before working, consult [Branch Registry](../governance/BRANCH_REGISTRY.md) and [Project Status Board](../governance/PROJECT_STATUS.md), then open the project's current working branch. Keep independent project histories separate.
