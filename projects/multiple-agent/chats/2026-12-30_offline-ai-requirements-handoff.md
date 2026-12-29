# Handoff — Multiple Agent: Offline Portable AI Requirements

**Date:** 30 December 2026  
**Project branch:** `project/multiple-agent`  
**Status:** ACTIVE — step-by-step discovery and learning; no implementation started.

## User's objective

Create a free, offline-capable AI agent system that can be carried on an external SSD. The user wants to learn step by step in simple language and complete one step at a time. Do not overwhelm the user with a full technical dump.

## Confirmed hardware and portability

- External SSD: 5 TB, already owned, reported completely empty.
- Target operating system: Windows.
- Primary host: laptop.
- System RAM: 8 GB.
- GPU: NVIDIA; exact model and dedicated VRAM are still unknown.
- SSD is intended to carry models, agent programs, configuration, memory, task data, logs and backups between compatible Windows computers.
- The host computer supplies CPU/RAM/GPU resources; the SSD does not provide compute.
- No formatting, partitioning, encryption or installation has been performed.

## Confirmed decisions and requirements

### Token/context preference
User chose **maximum context availability**. Use as much of the selected model's supported context window as practical, subject to RAM/VRAM, model limits and system stability. This is not unlimited context and must not cause avoidable crashes.

### Security and self-improvement
User explicitly chose **Option A — no self-modification**:
- Agents may inspect their performance and suggest improvements.
- They may not modify their own source code, security rules or configuration.
- They may not deploy their own changes.
- Every self-improvement opportunity must trigger a **HIGH PRIORITY** notification to the user.
- Notification must explain what, why, expected benefits, risks and affected files/components.
- Implementation requires the user's explicit approval. Use a separate test copy, verification and rollback path after approval.

### Guardrails
User asked for guardrails and simple explanations of why they exist. Required design areas include:
- Least privilege and folder allowlists.
- Separate read/write/delete/execute permissions.
- Human approval for sensitive/destructive actions.
- File protection and backups.
- Command/script restrictions.
- Privacy and credential protection.
- Input validation and treatment of documents/web content as untrusted.
- Output validation and honest failure reporting.
- Tool authorisation, health checks, failure detection and recovery.
- Agent isolation.
- Protected audit logs.
- Memory validation/versioning.
- Safe stopping when a risky action is uncertain.

These are requirements to design and implement, not controls already installed. Exact general permission mode and network-access policy remain open. The overall goal is offline operation, but do not claim the device/network has already been configured.

### Reliability
The system should detect failures, retry only when safe, use genuinely independent fallbacks where available, notify the user when blocked, preserve task state, verify results and recover after crashes, power loss, SSD disconnection or bad updates.

## Hardware implications already explained

- SSD = model/data storage.
- RAM = working memory for programs and model execution.
- GPU = processor for parallel calculations.
- VRAM = memory on the NVIDIA graphics card.
- Model parameter sizes and quantisation were introduced conceptually.
- 8 GB RAM constrains practical local model choices. Do not promise large models or simultaneous large multi-model execution.
- Exact GPU/VRAM must be identified before model selection.

## Earlier illustrative storage allocation

A draft allocation was discussed (2 TB models, 300 GB software/tools, 500 GB memory/knowledge, 1 TB backups, 200 GB logs/temp/updates, 1 TB expansion). This was illustrative only and is not approved as a partition plan. Do not format the SSD using it.

## Current progress

The assistant most recently asked the user to identify the NVIDIA GPU model and dedicated VRAM using:
1. Ctrl + Shift + Esc.
2. Task Manager → Performance → GPU.
3. Read the GPU name and Dedicated GPU Memory.

**Next step:** Continue from that question. Do not repeat it or jump to installation. Once the GPU/VRAM is known, explain what it means for local model choices in simple language.

## Repository records

Canonical project context: `projects/multiple-agent/MASTER_CONTEXT.md`  
Project overview: `projects/multiple-agent/README.md`  
This handoff: `projects/multiple-agent/chats/2026-12-30_offline-ai-requirements-handoff.md`

No code or software has been installed or deployed.
