# Multiple Agent

**Status:** ACTIVE — requirements discovery and step-by-step learning  
**Working branch:** `project/multiple-agent`

## Purpose

Build a free, locally running, offline-capable AI agent system that can be carried on the user's 5 TB external SSD and run on compatible Windows computers.

The user wants to be taught in simple language, one step at a time. Do not dump the full implementation or begin installation prematurely.

## Confirmed baseline

- 5 TB external SSD owned by the user; user reports it is empty.
- Target host OS: Windows.
- Primary host: laptop with 8 GB RAM and an NVIDIA GPU.
- Exact GPU model and dedicated VRAM remain unknown.
- Maximum practical model context is preferred, bounded by real hardware and stability.
- Agents must not modify their own source code, security rules or configuration.
- Agents must always send a HIGH PRIORITY notification when they identify a self-improvement opportunity, explaining the proposal, rationale, benefits, risks and affected components. Implementation requires explicit user approval.
- Guardrails, tool-failure handling, auditability and recovery are required design areas.

## Important limitations

The SSD stores models and agent data; the host computer supplies compute, RAM and GPU memory. Portability across Windows computers does not guarantee that every model will run on every host. No disk formatting, encryption, model/runtime installation or agent implementation has yet been performed.

## Project records

- [Master Context](MASTER_CONTEXT.md) — canonical requirements, decisions, unknowns and current status.
- [Session Handoff](chats/2026-12-30_project-initialization_HANDOFF.md) — project initialization and earlier discovery record.

## Working principles

- Teach one concept at a time in simple language and explain why it matters.
- Separate confirmed decisions from proposals and unresolved questions.
- Enforce security outside the language model where possible; prompt-only rules are not sufficient.
- Use least privilege, human approval for sensitive actions, agent isolation, protected logs, validation and recoverable backups.
- Detect failures, preserve task state and never claim success without verification.
- Never allow self-modification or autonomous deployment.
- Do not modify unrelated CLICKER projects.
- Verify repository writes and report exact paths and branch.
