#!/usr/bin/env python3
"""Validate engineering-knowledge-agent project structure."""

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
errors = []
checks = 0


def check(condition: bool, msg: str) -> None:
    global checks
    checks += 1
    if not condition:
        errors.append(msg)


required_files = [
    "sources.yaml",
    "README.md",
    "AGENTS.md",
    "mcp.json.example",
    ".cursor/agents/knowledgebase.md",
    ".cursor/skills/query-knowledge-base/SKILL.md",
    ".cursor/rules/knowledge-only.mdc",
    "docs/.gitkeep",
    "setup.sh",
]

for f in required_files:
    check((ROOT / f).exists(), f"Missing required file: {f}")

agent = (ROOT / ".cursor/agents/knowledgebase.md").read_text()
check('name: knowledgebase' in agent, "Subagent missing name: knowledgebase")
check('description:' in agent, "Subagent missing description")
check('Use proactively' in agent, "Subagent description should include 'Use proactively'")

skill = (ROOT / ".cursor/skills/query-knowledge-base/SKILL.md").read_text()
check('sources.yaml' in skill, "Skill should reference sources.yaml")
check('## Answer' in skill, "Skill should define output template")

rule = (ROOT / ".cursor/rules/knowledge-only.mdc").read_text()
check('alwaysApply: true' in rule, "Rule should have alwaysApply: true")

mcp = json.loads((ROOT / "mcp.json.example").read_text())
servers = mcp.get("mcpServers", {})
for name in ("atlassian", "box", "github", "slack"):
    check(name in servers, f"mcp.json.example missing server: {name}")

mcp_path = ROOT / ".cursor/mcp.json"
if mcp_path.exists():
    json.loads(mcp_path.read_text())
    print("  .cursor/mcp.json: OK")
else:
    print("  WARN: .cursor/mcp.json not found — run: ./setup.sh or cp mcp.json.example .cursor/mcp.json")

print(f"Ran {checks} checks.")
if errors:
    print("FAILED:")
    for e in errors:
        print(f"  - {e}")
    sys.exit(1)

print("All checks passed.")
