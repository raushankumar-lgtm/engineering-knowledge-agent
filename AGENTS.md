# Engineering Knowledge Agent

This repository is a **dedicated knowledge workspace** for Cursor. It is not a code project — it is a configured environment for querying your team's knowledge sources.

## For humans

1. Edit `sources.yaml` with your Box, Jira, Slack, and Git source IDs.
2. Open this folder in Cursor (dedicated window recommended).
3. Ask questions about tickets, incidents, runbooks, or past problems.

See [README.md](README.md) for full setup instructions.

## For agents

- **Subagent:** `knowledgebase` — defined in `.cursor/agents/knowledgebase.md`
- **Skill:** `query-knowledge-base` — workflow in `.cursor/skills/query-knowledge-base/SKILL.md`
- **Rule:** `knowledge-only` — always-on source restriction in `.cursor/rules/knowledge-only.mdc`
- **Registry:** `sources.yaml` — read this first to scope all searches

When answering knowledge questions:
1. Read `sources.yaml`
2. Follow the `query-knowledge-base` skill
3. Cite every source
4. Never answer from general knowledge

## Example queries

- `What was the problem in ENG-12345 and how was it solved?`
- `Have we dealt with Redis connection timeouts before?`
- `What does our deployment runbook say about rollbacks?`
- `Find all Slack discussions about the March outage`
