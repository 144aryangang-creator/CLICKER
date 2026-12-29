# CLICKER — Repository-wide AI Instructions

## Purpose
CLICKER is the source-of-truth workspace for durable project files and context across AI chats. These rules apply repository-wide.

## Mandatory context loading
At the start of every task:
1. Read this file (`/AGENTS.md`).
2. Read the root `README.md`, if present.
3. Read the relevant project's `README.md` and `MASTER_CONTEXT.md`.
4. Read the latest relevant handoff, decision log, and referenced source-of-truth documents.
5. Inspect the relevant folder, existing files, and branch before editing.
6. Report missing, inaccessible, conflicting, or outdated context. Never guess missing history.

Load only context relevant to the task. Keep unrelated projects isolated.

## Project documentation standard
Every established project should have:
- `README.md`: purpose, scope, status, entry points, and links to key files.
- `MASTER_CONTEXT.md`: canonical maintained context and current project state.
- `chats/`: dated handoffs for substantial chat sessions.
- `sources/original/`: immutable original inputs, when applicable.
- Separate working data, validated data, and final outputs when applicable.

Name substantial chat handoffs `YYYY-MM-DD_short-topic_HANDOFF.md`.

Each handoff must record:
- Purpose and scope
- Context and source files consulted
- Work completed
- Files created, changed, or inspected (repository-relative paths)
- Confirmed facts and user-approved decisions
- Provisional information and assumptions
- Open questions and blockers
- Exact next steps
- Instructions for the next AI session to reload relevant context

Update relevant README files, master context, and indexes when important files or project state change. Use repository-relative links.

## Truth and status labels
Use these labels consistently:
- **CONFIRMED** — explicitly supplied/approved by the user or verified against an authoritative source.
- **PROVISIONAL** — plausible but not confirmed.
- **OPEN** — requires an answer or verification.
- **ASSUMPTION** — temporary assumption; never state as fact.
- **SUPERSEDED** — retained for history but replaced by a newer confirmed decision.

Never silently promote assumptions or provisional information to confirmed facts. Preserve contradictions and ask for clarification when they affect correctness. Record corrections and provenance.

Source-of-truth priority:
1. Current explicit user instruction
2. Verified original source data and user-approved corrections
3. Project master context and approved decision log
4. Latest relevant dated handoff
5. Other notes, drafts, summaries, and inferences

Flag conflicts rather than silently choosing a source.

## Naming and repository structure
Use descriptive, stable names. Avoid vague names such as `misc`, `final2`, or `latest_new`. Adapt this structure to actual project needs; do not create empty filler folders.

```text
CLICKER/
├── AGENTS.md
├── README.md
├── docs/
│   ├── README.md
│   └── decisions/
├── projects/
│   └── <project-name>/
│       ├── README.md
│       ├── MASTER_CONTEXT.md
│       ├── chats/
│       ├── sources/original/
│       ├── data/working/
│       ├── data/validated/
│       ├── outputs/
│       ├── scripts/
│       └── archive/
└── shared/
    ├── README.md
    └── templates/
```

Keep raw inputs separate from edited data and published outputs. Maintain one canonical master context per project; link to it rather than duplicating it.

## Project and chat isolation
- Keep unrelated projects in separate folders.
- Do not mix project-specific source data, decisions, or handoffs.
- If a chat covers multiple projects, create separate handoffs and cross-link only when useful.
- Use branches for meaningful parallel work, experiments, or explicitly requested workflows; do not create them unnecessarily.
- Record reasons for moving work between projects and update links.

## Source data and sensitive information
Preserve original source files unchanged. Record source filename, date, origin, and transformations when known. Document units, currencies, time zones, date formats, schemas, and calculation rules where relevant.

Never fabricate missing data, silently alter source records, or overwrite user originals. Never commit credentials, tokens, passwords, or other secrets.

## Editing and Git discipline
Before editing, confirm repository, project, branch, target path, and existing file state. Read files being modified. Make the smallest coherent change and preserve unrelated approved content.

After editing:
- Verify the operation result.
- Read changed files back from GitHub when possible.
- Check affected links, indexes, names, and cross-references.
- Update master context and handoff when project state or decisions change.
- Use clear commit messages.

Never claim a file was created, changed, committed, or verified unless the relevant operation succeeded. Do not delete, bulk-move, or restructure project data without user approval.

## Final response after repository work
Report what was completed, exact repository-relative paths, branch/commit status when available, what was read back and verified, and remaining blockers.

## Completion checklist
- [ ] Correct repository, project, and branch selected
- [ ] Required context and source files read
- [ ] Facts, decisions, and uncertainties labelled correctly
- [ ] Files named and placed predictably
- [ ] Relevant README, master context, and indexes updated
- [ ] Dated handoff created for substantial work
- [ ] Changes read back and verified where possible
- [ ] Final response reports exact paths and truthful status

**Core rule:** Every new AI session must locate the correct project, load authoritative context, distinguish confirmed facts from unresolved items, and continue without relying on hidden chat history.


## CLICKER session bootstrap trigger
When the user says **"Open CLICKER"**, **"Open the CLICKER repo"**, or asks to continue work in this repository, treat it as a session-initialization command:
1. Confirm repository and branch.
2. Read `/AGENTS.md`, `/MASTER_PROMPT.md`, and `/README.md`.
3. Identify the project relevant to the user's task.
4. Read that project's README, MASTER_CONTEXT, latest relevant handoff, decision records, and linked authoritative sources.
5. Inspect current files before acting and provide the initialization report specified in MASTER_PROMPT.md.

The master prompt is the reusable bootstrap for new AI chats. A repository cannot force a new ChatGPT conversation to load itself automatically: the chat must have repository access and receive the bootstrap prompt or an equivalent instruction. Do not claim automatic loading if it has not actually occurred.


## CLICKER workflow improvements (additive standard)

Before asking the user or a department for information, inspect relevant repository files, supplied files and available authoritative/public sources. Request only information that is missing, incomplete, conflicting, outdated, inaccessible or requires approval. Every collection item must explain exactly what it refers to and why it is needed.

Use shared templates when they add value:
- `shared/templates/PROJECT_CHARTER.md`
- `shared/templates/SOURCE_REGISTER.md`
- `shared/templates/DECISION_REGISTER.md`
- `shared/templates/TASK_REGISTER.md`
- `shared/templates/DATA_COLLECTION_REGISTER.md`
- `shared/templates/REQUIREMENT_REGISTER.md`
- `shared/templates/VALIDATION_CHECKLIST.md`
- `shared/templates/HANDOFF.md`

Do not create administrative paperwork for trivial tasks. Use the lightest structure that provides real value.

## Branch registry and cross-project status

Before opening or continuing a project, consult `governance/BRANCH_REGISTRY.md` and `governance/PROJECT_STATUS.md`. Then inspect the latest head of the listed working branch. `main` is not presumed to contain the latest project records.

Keep project branches isolated. Do not merge entire project branches into `main` merely to expose their status. Update the registry and project index instead. A merge requires an explicit reason and must preserve existing project data and history.

## Workflow quality

Apply `governance/WORKFLOW_STANDARD.md` as the shared execution standard: define scope, discover existing information first, classify gaps, preserve provenance, plan dependencies, execute in verifiable stages, record approvals, validate deliverables and hand off the exact next step.

Do not change a user's existing workflow, data model, approved file format, architecture or system merely to conform to a template. Templates are optional aids, not mandatory replacements for a working project-specific system.

## Automated checks

The lightweight structural validation is in `scripts/validate_clicker.py` and runs through `.github/workflows/clicker-quality.yml`. Treat a failing check as a signal to inspect and fix the structural issue; do not bypass it by weakening project evidence or deleting valid records.
