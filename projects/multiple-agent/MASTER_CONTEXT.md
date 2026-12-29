# Multiple Agent — Master Context

**Last updated:** 30 December 2026  
**Status:** ACTIVE — requirements discovery and learning  
**Working branch:** `project/multiple-agent`

## 1. Project purpose

The user wants to recreate an AI agent system as a **free, locally running, offline-capable Multiple Agent system** that can be carried on an external SSD and run on compatible Windows computers.

The project must be developed step by step. The user explicitly asked to be taught each concept in simple language and to complete each step one at a time. Do not dump the entire implementation plan or rush into installation.

## 2. Confirmed project and hardware facts

- Project name: **Multiple Agent**.
- Repository: `144aryangang-creator/CLICKER`.
- Dedicated working branch: `project/multiple-agent`.
- User's stated goal: recreate an Agent; detailed identity and original design are still unknown.
- Intended storage: **5 TB external SSD**, already owned.
- User says the SSD is **completely empty**.
- Intended host operating system: **Windows**.
- Primary host computer: **laptop**.
- Installed system RAM: **8 GB**.
- GPU vendor: **NVIDIA**.
- Exact NVIDIA GPU model and dedicated VRAM: **UNKNOWN — must be checked before selecting models**.
- Portability goal: keep models, agent software, configuration, memory, task state and project data on the external SSD so the environment can be carried between compatible Windows computers.
- The SSD stores files; the host computer supplies CPU, RAM and GPU compute. Portability does not guarantee that every model will run on every host.
- No SSD formatting, partitioning, encryption or software installation has been performed/approved in this learning sequence.

## 3. Confirmed security and autonomy requirement

### 3.1 No self-modification — explicit user decision

The user selected **Option A: No self-modification**.

Agents may:
- Analyse their own performance and identify bugs, inefficiencies or improvement opportunities.
- Prepare proposals describing the issue, rationale, expected benefit, risks and affected files/components.

Agents must not:
- Modify their own source code.
- Modify their own security rules or configuration.
- Deploy changes to themselves.
- Treat a recommendation as permission to implement it.

**Mandatory high-priority notification:** Whenever an agent identifies a self-improvement opportunity, it must notify the user at **HIGH PRIORITY**. The notification must explain what could be improved, why, expected benefits, risks and affected components. The opportunity must not be silently discarded or implemented. Implementation remains subject to the user's explicit approval. Even after approval, use a separate test copy, verification and rollback path; do not allow autonomous deployment.

### 3.2 Guardrails

The user explicitly asked that guardrails be included and that each be explained in simple language during the teaching process.

The following are required design areas to implement and explain:
- Least-privilege permissions and folder allowlists.
- Separate read, write, delete and execute permissions.
- Human approval for sensitive/destructive actions.
- File protection and recoverable backups.
- Command/script execution restrictions.
- Data privacy and credential protection.
- Input validation and untrusted-content handling (documents/web content must not override system policy).
- Output/result validation; never claim success without verification.
- Tool authorisation, health checks, failure detection and recovery.
- Agent isolation and bounded inter-agent permissions.
- Protected audit logs.
- Memory write validation and versioning.
- Safe failure behaviour: if a risky action is uncertain, stop and ask.

These protections must be enforced by software outside the language model where possible. A prompt-only instruction is not an adequate security boundary.

**Important status distinction:** These are required design principles, not yet implemented controls. The user's exact general permission mode (e.g. strict read-only by default vs. balanced access in approved folders) and detailed network-access policy remain to be finalised. The overall project goal is offline operation; do not claim that all network access has been explicitly configured or disabled yet.

## 4. Reliability and tool-failure requirements

The system must be designed so that a single tool/agent failure does not silently corrupt work or make the whole system appear successful.

Required behaviours:
1. Detect and record tool/agent failures.
2. Retry only when appropriate and safe.
3. Use a fallback only when it is genuinely available and sufficiently independent.
4. Notify the user when a task cannot continue or needs intervention.
5. Preserve task state so work can resume.
6. Verify outputs and report failures honestly.
7. Protect backups and audit logs from ordinary agent deletion.
8. Plan for crashes, power loss, unexpected SSD disconnection, bad updates and configuration corruption.

## 5. Token and model decisions

- User chose **maximum context availability** for token management.
- Interpret this as using as much of a model's supported context window as practical, within actual hardware, memory, model and stability limits. It does **not** mean unlimited context.
- Avoid arbitrary low token budgets as a default, but monitor memory use and prevent out-of-memory crashes.
- User has been taught that tokens are text-processing units and that local inference normally has no per-token API fee, while still consuming hardware resources and electricity.
- User has been introduced to model parameter sizes (e.g. 7B/14B/32B/70B) and quantisation (e.g. FP16/8-bit/4-bit). No model family, runtime or quantisation level has been selected.
- With 8 GB system RAM, model choice must be conservative until the exact NVIDIA GPU and VRAM are known. Multiple agent roles do not imply that multiple large models can run simultaneously. Consider one local model serving multiple agent roles or sequential model loading if appropriate, after hardware assessment.

## 6. Proposed storage planning — not approved/final

An initial illustrative 5 TB allocation was discussed:
- Models: 2 TB.
- Agent programs/tools: 300 GB.
- Memory/knowledge: 500 GB.
- Backups/recovery: 1 TB.
- Logs/temp/updates: 200 GB.
- Expansion: 1 TB.

This is only a draft illustration, not a final partition or folder plan. Do not format or partition the SSD based on it. Confirm actual capacity, filesystem, encryption support, backup strategy and host compatibility first.

## 7. Learning and interaction rules

- Teach one concept at a time, in simple language.
- Explain why each component exists and what failure/risk it addresses.
- Ask only the next necessary question; do not dump multiple unrelated setup tasks.
- Do not begin installation or destructive disk operations before the relevant checks and explicit user go-ahead.
- Distinguish confirmed decisions, proposed design and unresolved questions.
- Maintain the master context and handoff as the durable project record.

## 8. Open requirements and next learning steps

1. Identify the exact NVIDIA GPU model and dedicated VRAM.
2. Confirm laptop CPU and Windows version/build when needed.
3. Assess SSD connection/interface and actual reported capacity/health.
4. Teach and decide portable SSD filesystem and encryption/recovery approach before formatting.
5. Define the exact permission mode and network policy.
6. Identify the original agent/system being recreated and inspect existing CLICKER material for evidence.
7. Design local model/runtime and agent orchestration within the actual hardware limits.
8. Specify tool interfaces, isolation, guardrails, monitoring, task persistence and recovery.
9. Implement incrementally with tests and user approval.

## 9. Current state

**CONFIRMED:** Portable 5 TB external SSD is owned and empty; Windows laptop; 8 GB RAM; NVIDIA GPU; maximum-context preference; no self-modification with mandatory high-priority self-improvement notifications; guardrails are required and must be taught simply.

**UNKNOWN:** Exact GPU/VRAM, CPU, Windows version, SSD interface/health/capacity verification, original agent identity, exact permission/network policy, architecture, model/runtime and implementation details.

**NOT DONE:** No disk formatting, encryption, model download, runtime installation, agent code or deployment.

## 10. Next action

Continue the hardware lesson by asking the user to identify the exact NVIDIA GPU model and its dedicated VRAM in Windows Task Manager (Performance → GPU). Do not select a model or install software until this is known.
