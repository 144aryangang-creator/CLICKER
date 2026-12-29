# CLICKER

**CLICKER** is the central repository for durable project context, source files, working records, and handoffs used across AI-assisted work.

## Start here

- [`AGENTS.md`](AGENTS.md) — mandatory repository-wide rules. Read this before doing any work.
- [`MASTER_PROMPT.md`](MASTER_PROMPT.md) — copy/paste bootstrap prompt for opening CLICKER in a new AI chat.
- [`docs/README.md`](docs/README.md) — documentation and decision-record index.
- [`projects/README.md`](projects/README.md) — project directory index.
- [`shared/README.md`](shared/README.md) — shared templates and cross-project resources.

## How to start a new AI session

1. Give the AI access to this GitHub repository.
2. Send [`MASTER_PROMPT.md`](MASTER_PROMPT.md) or say **"Open CLICKER"** after providing the bootstrap instructions in that chat.
3. The AI must read `AGENTS.md`, this README, and the relevant project's `README.md`, `MASTER_CONTEXT.md`, and latest handoff before acting.
4. State the task. The AI should continue from verified repository records, not assumptions or hidden chat history.

## Repository structure

```text
/
├── AGENTS.md
├── MASTER_PROMPT.md
├── README.md
├── docs/
│   ├── README.md
│   └── decisions/
├── projects/
│   ├── README.md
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

Only create folders and project files when they serve an actual need. See [`AGENTS.md`](AGENTS.md) for naming, evidence, source preservation, editing, verification, and handoff rules.

## Important limitation

GitHub repository instructions are not automatically injected into every new ChatGPT conversation just because the repository is mentioned. The new chat needs GitHub access and the bootstrap prompt (or equivalent instruction) to load the repository's rules.

## CLICKER workflow system

CLICKER retains its existing name and project-per-branch model. The central workflow layer is additive:
- [Branch Registry](governance/BRANCH_REGISTRY.md) — maps independent projects to their working branches.
- [Project Status Board](governance/PROJECT_STATUS.md) — current active, paused and closed work.
- [Workflow Standard](governance/WORKFLOW_STANDARD.md) — shared inspect-first, gap-only, evidence-led execution.
- [Shared templates](shared/templates/) — reusable project, source, decision, task, collection, requirement, validation and handoff formats.

Run `python scripts/validate_clicker.py` for a basic structural check. GitHub Actions runs the same check on pushes and pull requests.

The project registry does not merge project branches into `main`; it makes them discoverable while preserving project isolation.
