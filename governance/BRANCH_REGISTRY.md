# CLICKER Branch Registry

**Agent name:** CLICKER  
**Default branch:** `main`  
**Registry baseline:** 30 December 2026

## Branch policy

- `main` contains repository-wide instructions, shared templates, governance records and project records intentionally maintained on the default branch.
- A `project/<name>` branch is the working home for that independent project.
- Project branches remain isolated. Do not merge an entire project branch into `main` merely to make it discoverable.
- Update this registry when a branch is created, renamed, paused, resumed, closed or intentionally merged.
- Before editing a project, inspect the latest head of its working branch. Do not assume `main` contains the newest project data.
- Keep source records, deliverables and handoffs in the project branch unless an explicit merge decision is made.

## Current projects and branches

| Project | Working branch | Status | Current position |
|---|---|---|---|
| Library Management System | `project/library-management-system` | ACTIVE | Standalone, completely offline LMS; requirements/design and staged build planning. CAPT sticker production is a completed separate workstream. |
| Assessment of CCTNS | `project/assessment-of-cctns` | ACTIVE | Annexure I and II reviewed; field visits to 2–3 police stations are pending. Separate station observations and State-level confirmation are required. |
| Multiple Agent | `project/multiple-agent` | ACTIVE | New project workspace initialized to reconstruct an AI agent system; requirements and architecture discovery are pending. |
| CAPT Website Data Collection, Data Update and Design | `project/website-data-collection-design` | PAUSED | Missing-data-only workbook prepared; awaiting administrative circulation and departmental responses. |
| MP Nagar Police Station — MOB Field Validation | `main` | CLOSED | Administrative closeout recorded; unresolved answers and evidence boundaries retained in the main-branch project folder. |

## Project branch-head snapshot

Point-in-time project branch heads observed on 30 December 2026. The default branch head is intentionally not recorded here because this registry itself is updated on `main`.

| Branch | Observed head |
|---|---|
| `project/library-management-system` | `c4014d59743ef550488b33d90fa39ca9868afcb4` |
| `project/website-data-collection-design` | `f5e3430ea2c35624863585b2856fc2482cb475a5` |
| `project/assessment-of-cctns` | `da35ff29890aaaff4f282839c2cdb74282ce67ba` |
| `project/multiple-agent` | `4705ede9978da96a9bcdaf76d8dce12cf55d22aa` |

## Working procedure

1. Identify the relevant project.
2. Consult this registry and `projects/README.md`.
3. Open the listed working branch and inspect its latest commit/tree.
4. Read its project README, master context, latest relevant handoff and source records.
5. Make project changes only on the correct branch.
6. Update this registry and the project index when branch identity or status changes.
7. Do not merge project histories unless explicitly authorised or required by an approved closeout plan.
