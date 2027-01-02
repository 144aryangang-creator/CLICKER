# CLICKER Branch Registry

**Agent name:** CLICKER  
**Default branch:** `main`  
**Registry baseline:** 2 January 2027

## Branch policy
- `main` contains repository-wide instructions, shared templates, governance records and project records intentionally maintained on the default branch.
- A `project/<name>` branch is the working home for that independent project.
- Keep project branches isolated; do not merge entire project branches into `main` merely to make them discoverable.
- Update this registry when a branch is created, renamed, paused, resumed, closed or intentionally merged.
- Inspect the latest head of a project's working branch before editing; do not assume `main` has the latest project data.

## Current projects and branches
| Project | Working branch | Status | Current position |
|---|---|---|---|
| Library Management System | `project/library-management-system` | ACTIVE | Standalone offline LMS; requirements/design and staged build planning. CAPT sticker production is a completed separate workstream. |
| Assessment of CCTNS | `project/assessment-of-cctns` | ACTIVE | Annexure I and II reviewed; 2–3 police-station visits pending. |
| Multiple Agent | `project/multiple-agent` | ACTIVE | Agent reconstruction workspace initialized; requirements and architecture discovery pending. |
| Room Design and Layout | `project/room-design-layout` | ACTIVE | White-wall Drone Room GLB revision 2 with all 18 original posters distributed across four walls, Wall A door relocation, final reference plan and 13-slide PowerPoint delivered; preview review/site verification pending. |
| CAPT Website Data Collection, Data Update and Design | `project/website-data-collection-design` | PAUSED | Missing-data-only workbook prepared; awaiting circulation and departmental responses. |
| MP Nagar Police Station — MOB Field Validation | `main` | CLOSED | Administrative closeout recorded; unresolved answers and evidence boundaries retained. |

## Project branch-head snapshot
Point-in-time branch heads recorded when each project was last updated or inspected.

| Branch | Observed head |
|---|---|
| `project/library-management-system` | `c4014d59743ef550488b33d90fa39ca9868afcb4` |
| `project/website-data-collection-design` | `f5e3430ea2c35624863585b2856fc2482cb475a5` |
| `project/assessment-of-cctns` | `da35ff29890aaaff4f282839c2cdb74282ce67ba` |
| `project/multiple-agent` | `4705ede9978da96a9bcdaf76d8dce12cf55d22aa` |
| `project/room-design-layout` | `14ddd93f725fec1b96b5094e2d9fe2678ac6c5fb` |

## Working procedure
1. Identify the relevant project.
2. Consult this registry and `projects/README.md`.
3. Inspect the listed working branch and latest commit.
4. Read the project README, master context and latest relevant handoff.
5. Make project changes only on the correct branch.
6. Update this registry and project index when branch identity or status changes.
7. Do not merge project histories without an explicit reason and approval.
