#!/usr/bin/env python3
"""Reject provider-specific assumptions in shared pstack instructions."""

from pathlib import Path
import re
import sys


ROOT = Path(__file__).resolve().parents[1]
RULES = [
    (r"\.cursor/(?:skills|rules|projects|plugins|worktrees)|api2\.cursor\.sh", "provider-specific path or endpoint"),
    (r"\b(?:Task|AskQuestion|SendToUser|update_state|generalPurpose)\b", "foreign tool or agent name"),
    (r"\b(?:subagent_type|run_in_background|cloud_base_branch)\s*:", "provider-specific spawn argument"),
    (r"\breadonly\s*:\s*(?:true|false)", "provider-specific permission argument"),
    (r"\b(?:claude-(?:opus|sonnet|haiku|fable)-|gemini-\d|grok-\d|gpt-\d)", "hard-coded model ID"),
    (r"/loop\b|alwaysApply:\s*true", "provider-specific wake or rule syntax"),
]


def instruction_issues(text):
    issues = []
    for number, line in enumerate(text.splitlines(), 1):
        for pattern, message in RULES:
            if re.search(pattern, line):
                issues.append((number, message))
    return issues


def check_compatibility(plugin):
    errors = []
    entries = sorted((plugin / "skills").glob("*/SKILL.md"))
    if not entries:
        errors.append("No shared skills found")
    for path in sorted((plugin / "skills").rglob("*.md")):
        for number, message in instruction_issues(path.read_text(encoding="utf-8")):
            errors.append(f"{path.relative_to(plugin)}:{number}: {message}")
    for path in entries:
        if "[runtime guidance](../../docs/harness/README.md)" not in path.read_text(encoding="utf-8"):
            errors.append(f"{path.relative_to(plugin)}: missing runtime guidance")
    guidance = plugin / "docs/harness/README.md"
    content = guidance.read_text(encoding="utf-8")
    for name in ["t3-code", "codex", "claude-code", "grok", "hermes", "models"]:
        if not (plugin / f"docs/harness/{name}.md").is_file() or f"./{name}.md" not in content:
            errors.append(f"Missing runtime guide or link: {name}")
    if errors:
        raise ValueError("Compatibility check failed:\n" + "\n".join(errors))
    return len(entries)


if __name__ == "__main__":
    try:
        count = check_compatibility(ROOT / "plugins/pstack-skills")
        print(f"Validated {count} shared skills for T3, Codex, Claude Code, Grok, and Hermes portability.")
    except (ValueError, OSError) as error:
        sys.exit(str(error))
