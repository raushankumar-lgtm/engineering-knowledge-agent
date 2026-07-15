# Testing the Knowledgebase Subagent

## Automated validation

```bash
python3 validate.py
```

Checks project structure, subagent frontmatter, skill workflow, rules, and MCP example config.

## Setup (required once)

```bash
./setup.sh
```

This copies `mcp.json.example` → `.cursor/mcp.json`. Open the project in Cursor and reload the window.

## Smoke tests

### 1. Local docs search (no MCP required)

After opening this project in Cursor:

```
Use the knowledgebase subagent: What was the checkout timeout incident and how was it fixed?
```

**Expected:** Answer cites `docs/sample-incident.md` with Redis pool fix and PR #456. No general-knowledge filler.

### 2. Jira ticket lookup (requires Atlassian MCP)

1. Set `jira.cloud_id` and `default_projects` in `sources.yaml`
2. Authenticate Atlassian MCP in Cursor
3. Ask:

```
Use the knowledgebase subagent to look up <YOUR-TICKET-KEY>
```

**Expected:** Structured answer with Jira citation, plus Git/Box/Slack sections if configured and data exists.

### 3. Cross-source synthesis (all MCPs)

```
Have we seen Redis connection pool issues before?
```

**Expected:** Parallel search across Jira, Box, Git, Slack (scoped by `sources.yaml`), cited synthesis, and a Gaps section for empty sources.

## What to verify

- [ ] Subagent is invoked (or explicitly delegatable via `knowledgebase`)
- [ ] Answer includes `## Answer`, `## Details`, `## Sources`
- [ ] No uncited factual claims
- [ ] Missing sources listed under `## Gaps`
- [ ] Agent refuses when asked something not in any source (e.g. "What is the capital of France?")
