# Engineering Knowledge Agent

A dedicated Cursor workspace for answering questions from your team's knowledge sources: **git repos**, **Box**, **Jira**, and **Slack**.

Open this repo in its own Cursor window (separate from your coding projects) to keep the agent in "knowledge mode."

## Quick start

1. **Install MCP config** — Copy the example config into `.cursor/` (required once):
   ```bash
   cp mcp.json.example .cursor/mcp.json
   ```
2. **Configure sources** — Edit [`sources.yaml`](sources.yaml) with your Box folder IDs, Jira cloud ID, Slack channel IDs, and GitHub repo names.
3. **Authenticate MCP servers** — Reload Cursor after opening this project. Connect Atlassian, Box, GitHub, and Slack via the MCP tools panel (OAuth where required).
4. **Set GitHub token** (if using GitHub MCP) — Export `GITHUB_PERSONAL_ACCESS_TOKEN` in your shell or add it to your environment.
5. **Ask questions** — Examples:
   - `What happened with ENG-12345?`
   - `Have we seen checkout timeouts before?`
   - `Use the knowledgebase subagent to find everything about PROJ-789`

## Project structure

```
engineering-knowledge-agent/
├── sources.yaml              # Source registry (edit this)
├── docs/                     # Local markdown knowledge
├── .cursor/
│   ├── mcp.json              # MCP server config
│   ├── agents/
│   │   └── knowledgebase.md  # Custom subagent
│   ├── skills/
│   │   └── query-knowledge-base/
│   └── rules/
│       └── knowledge-only.mdc
└── AGENTS.md
```

## Configuring sources.yaml

### Jira

- `cloud_id`: Get from Atlassian MCP `getAccessibleAtlassianResources` or your Jira URL (`https://yoursite.atlassian.net` → cloud ID via MCP).
- `default_projects`: Jira project keys to scope searches (e.g. `ENG`, `OPS`).

### Box

- `folders[].id`: Box folder ID from the web UI or Box CLI.
- Uncomment and fill in folder entries before querying Box.

### Slack

- `channels[].id`: Channel IDs starting with `C` (public), `G` (private), or `D` (DM). Not user IDs (`U…`).
- Use Slack MCP channel discovery or right-click channel → Copy link to extract ID.

### Git

- `repos[].path`: Local path relative to repo root (default: `./docs`).
- `repos[].remote`: GitHub `org/repo` for PR/issue search via GitHub MCP.

## MCP servers

| Server | Type | Auth |
|--------|------|------|
| Atlassian | HTTP | OAuth on first use |
| Box | HTTP | OAuth on first use |
| GitHub | stdio (npx) | `GITHUB_PERSONAL_ACCESS_TOKEN` env var |
| Slack | HTTP | OAuth on first use |

MCP config lives in `.cursor/mcp.json` (copy from `mcp.json.example`). Reload Cursor after changing it.

## Using the knowledgebase subagent

The subagent is defined in [`.cursor/agents/knowledgebase.md`](.cursor/agents/knowledgebase.md). Cursor delegates to it automatically when you ask knowledge questions, or you can invoke explicitly:

```
Use the knowledgebase subagent to look up ENG-12345
```

The subagent:
- Reads `sources.yaml` to scope searches
- Queries Jira, Box, Git, and Slack in parallel
- Returns cited, synthesized answers
- Refuses to answer from general knowledge

## Adding local knowledge

Drop markdown files into `docs/`. They are searched automatically alongside remote sources. Good candidates:

- Incident postmortems
- Runbooks
- Architecture decision records
- Onboarding guides

## Team sharing

Commit this repo to git and share with your team. Everyone gets the same subagent, rules, and MCP config. Each person authenticates their own MCP connections.

## Troubleshooting

| Problem | Fix |
|---------|-----|
| `.cursor/mcp.json` missing | Run `./setup.sh` or `cp mcp.json.example .cursor/mcp.json` |
| Subagent not found | Ensure `.cursor/agents/knowledgebase.md` exists; reload Cursor |
| MCP tools missing | Check `.cursor/mcp.json`; reload window; authenticate in MCP panel |
| Empty Box/Slack results | Fill in `sources.yaml` with real folder/channel IDs |
| Jira "cloud not found" | Set correct `cloud_id` in `sources.yaml` |
| GitHub search fails | Set `GITHUB_PERSONAL_ACCESS_TOKEN` with `repo` scope |
