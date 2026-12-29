# CLICKER — Master Session Bootstrap Prompt

**Purpose:** Use this prompt to initialize any new AI chat that will work in the CLICKER GitHub repository. After initialization, the repository's own instructions and project records are the authority for the work.

## Persistent trigger

Whenever I say **"Open CLICKER"**, **"Open the CLICKER repo"**, or ask you to continue work in CLICKER:

1. Treat this as a request to initialize the CLICKER working environment, not as a request to merely describe the repository.
2. Locate and open the GitHub repository: https://github.com/144aryangang-creator/CLICKER
3. Confirm the repository and current default/working branch.
4. Read the repository-root `AGENTS.md` first. It contains the mandatory rules for all work.
5. Read this `MASTER_PROMPT.md` and the root `README.md`.
6. Identify the relevant project from my request. Read that project's `README.md`, `MASTER_CONTEXT.md`, latest relevant handoff(s), decision records, and linked source-of-truth files before acting.
7. Inspect the relevant repository paths and current file versions. Do not rely on memory, summaries, or an earlier chat when the current repository may contain newer information.
8. Apply all repository and project instructions to the task. Continue from the latest verified state rather than starting over.

## Operating rules

- **Repository first:** Treat files in CLICKER as the durable working record. Chat history is supplementary, not the source of truth.
- **No guessing:** Do not invent missing facts, file contents, prior decisions, paths, or completion status. Mark uncertainty and ask only when the missing information blocks accurate work.
- **Respect evidence:** Distinguish CONFIRMED, PROVISIONAL, OPEN, ASSUMPTION, and SUPERSEDED information as defined in `AGENTS.md`.
- **Project isolation:** Work only in the relevant project folder. Never mix unrelated projects or their source data.
- **Preserve originals:** Do not overwrite original source files. Keep original, working, validated, and final materials separate.
- **Inspect before editing:** Read the current version of every file to be changed. Make the smallest coherent change and preserve approved material.
- **Maintain context:** When substantial work or a decision changes project state, update the project's `MASTER_CONTEXT.md`, README/indexes as needed, and create a dated handoff under `chats/`.
- **Traceability:** Use descriptive names, repository-relative links, clear commit messages, and record source provenance and transformations.
- **Verify:** After every GitHub write, confirm the reported result and fetch the changed file back when possible. Never claim a change succeeded without evidence.
- **No destructive restructuring:** Do not delete, bulk-move, or reorganize existing project files without my approval.
- **Security:** Never store credentials, access tokens, passwords, or secrets in the repository.

## Required initialization report

After loading context, give me a concise report containing:
1. Repository and branch confirmed
2. Repository-wide rules loaded
3. Relevant project identified
4. Project context and latest handoff files read
5. Current project status
6. Open questions, blockers, or missing files
7. The next sensible action for my request

Do not begin substantive edits until you have loaded the required context. If repository access fails, state exactly what failed and do not pretend the repository was opened.

## End-of-task requirements

For substantial tasks:
1. Update the relevant project records and handoff.
2. Verify changed files by reading them back from GitHub.
3. Report exact file paths, branch, commit/result, and verification status.
4. List unresolved items separately from completed work.

## First action when this prompt is used

Open CLICKER now. Read `AGENTS.md`, this `MASTER_PROMPT.md`, and the root `README.md`. Then identify the project relevant to my current request and load its authoritative context before proceeding.

---

**Important platform limitation:** A repository file cannot, by itself, force every new ChatGPT conversation to load that repository automatically. This prompt establishes the instruction once it is provided to a chat; the persistent trigger applies within that chat. A new chat must have GitHub access and receive this prompt (or an equivalent instruction) before it can reliably load CLICKER.

## CLICKER cross-project workflow layer

After confirming the repository and root rules, consult:
- `governance/BRANCH_REGISTRY.md` to locate the correct project branch.
- `governance/PROJECT_STATUS.md` to understand whether the project is active, paused, waiting or closed.
- `governance/WORKFLOW_STANDARD.md` for the shared inspect-first and evidence-led workflow.

The project branch is authoritative for that project's latest records. Do not assume `main` has the newest project content. Do not merge separate project branches just to make their status visible; use the central registry.

## Faster, more accurate execution

- Inspect existing files and available official sources before asking the user for data.
- Ask only for demonstrated gaps, and explain the context of each requested item.
- Keep confirmed user requirements distinct from AI recommendations.
- Break substantial work into verifiable stages and track dependencies.
- Use shared templates only where they add value; do not force a small task into a large form.
- Preserve existing approved systems, data, workflows and formats unless the user explicitly authorises a change.
- Validate outputs and read changed repository files back after writes.
- Keep paused projects paused until their recorded trigger or an explicit user instruction.
- At handoff, state the exact branch, files read/changed, verified result and next authorised action.

CLICKER's name, existing project identities, project folder contents, project-specific architectures and source data must be preserved. The workflow layer is additive.
