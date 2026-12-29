#!/usr/bin/env python3
"""Dependency-free structural checks for the CLICKER repository."""

from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
ROOT_FILES = ("README.md", "AGENTS.md", "MASTER_PROMPT.md")
GOVERNANCE_FILES = (
    "governance/BRANCH_REGISTRY.md",
    "governance/PROJECT_STATUS.md",
    "governance/WORKFLOW_STANDARD.md",
)
TEMPLATES = (
    "PROJECT_CHARTER.md",
    "SOURCE_REGISTER.md",
    "DECISION_REGISTER.md",
    "TASK_REGISTER.md",
    "DATA_COLLECTION_REGISTER.md",
    "REQUIREMENT_REGISTER.md",
    "VALIDATION_CHECKLIST.md",
    "HANDOFF.md",
)


def main() -> int:
    errors = []
    for name in ROOT_FILES + GOVERNANCE_FILES:
        if not (ROOT / name).is_file():
            errors.append(f"Missing required file: {name}")

    for name in TEMPLATES:
        path = ROOT / "shared" / "templates" / name
        if not path.is_file():
            errors.append(f"Missing shared template: shared/templates/{name}")

    projects = ROOT / "projects"
    if projects.is_dir():
        for folder in sorted(p for p in projects.iterdir() if p.is_dir()):
            if (folder / "README.md").is_file() and not (folder / "MASTER_CONTEXT.md").is_file():
                errors.append(f"Established project lacks MASTER_CONTEXT.md: projects/{folder.name}")

    registry_path = ROOT / "governance" / "BRANCH_REGISTRY.md"
    registry = registry_path.read_text(encoding="utf-8") if registry_path.is_file() else ""
    for branch in ("project/library-management-system", "project/website-data-collection-design"):
        if branch not in registry:
            errors.append(f"Branch registry does not list: {branch}")

    if errors:
        print("CLICKER validation: FAIL")
        for error in errors:
            print(f"ERROR: {error}")
        return 1

    print("CLICKER validation: PASS")
    print("Required root files, governance records, templates and local project contexts exist.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
