---
name: query-knowledge-base
description: Search and synthesize answers from configured knowledge sources (git repo, Box, Jira, Slack). Use when answering knowledge base questions, ticket lookups, incident history, or cross-source research.
---

# Query Knowledge Base

## Keywords

knowledge base, ticket lookup, what do we know, incident history, runbook, Jira ticket, Box document, Slack discussion, past incidents, how was it solved, problem statement, ENG-, PROJ-, search knowledge

## Overview

Search across configured knowledge sources and synthesize cited answers. Always read `sources.yaml` first to scope searches. Never answer from general knowledge.

---

## Step 1: Load source registry

Read `sources.yaml` from the project root. Use it to scope every search:

| Source | Scope from registry |
|--------|---------------------|
| Git | `git.repos[].path` (local) and `git.repos[].remote` (GitHub MCP) |
| Box | `box.folders[].id` and `box.hubs[].id` |
| Jira | `jira.cloud_id` and `jira.default_projects` |
| Slack | `slack.channels[].id` |

If a section is empty or commented out, skip that source and note it in the response.

---

## Step 2: Classify the question

| Type | Trigger | Route to |
|------|---------|----------|
| Ticket lookup | Jira key pattern (`ENG-123`, `PROJ-456`) or "ticket 12345" | Ticket workflow (Step 3A) |
| Topic search | "What is X", "How does Y work", "deployment process" | Parallel search (Step 3B) |
| Similarity search | "Have we seen X before", describes symptoms without ticket ID | Parallel search with symptom keywords (Step 3B) |

---

## Step 3A: Ticket lookup workflow

### 3A.1 Jira — primary source

```
getJiraIssue(cloudId="<from sources.yaml>", issueIdOrKey="ENG-123")
```

Extract: summary, description, status, resolution, assignee, comments, linked issues, remote links (GitHub PRs).

If only a numeric ID is given, search first:

```
searchJiraIssuesUsingJql(
  cloudId="<cloud_id>",
  jql="key ~ 'ENG-123' OR id = 12345"
)
```

### 3A.2 Git — linked code changes

1. Parse PR/commit URLs from the Jira issue description and comments.
2. For each configured remote repo, search GitHub MCP for the ticket key in PRs and commits.
3. Read local `docs/` for any files mentioning the ticket key.

### 3A.3 Box — related documents

1. Search scoped folders for the ticket key and Jira summary keywords.
2. For promising files, use Box AI Q&A or `get_file_content` for details.
3. Prefer Box AI over downloading raw files.

### 3A.4 Slack — team discussions

1. Search configured channels for the ticket key.
2. If few results, search for keywords from the Jira summary.
3. Capture channel name, message timestamp, and permalink when available.

### 3A.5 Synthesize

Structure as: **Problem → Investigation → Fix → Related artifacts**

---

## Step 3B: Parallel topic search workflow

### 3B.1 Extract search terms

From "Have we seen checkout timeouts under load?" → `checkout timeout load`

### 3B.2 Search all sources concurrently

#### Jira

Start with cross-system Rovo search:

```
search(cloudId="<cloud_id>", query="<search terms>")
```

For ticket-heavy results, follow up with JQL:

```
searchJiraIssuesUsingJql(
  cloudId="<cloud_id>",
  jql="text ~ '<terms>' AND project IN (ENG, OPS) ORDER BY updated DESC"
)
```

#### Box

1. Search within scoped folder IDs from `sources.yaml`.
2. Use Box AI Q&A on relevant files for extraction and summarization.
3. Space Box AI calls 1–2 seconds apart (rate limits).

#### Git

1. Grep/search local `docs/` directory.
2. GitHub MCP: search issues, PRs, and commits in configured repos.

#### Slack

Search configured channels for the query terms. Scope to channel IDs from `sources.yaml`.

### 3B.3 Fetch details selectively

Prioritize fetching full content for:
1. Official documentation (Confluence pages, Box runbooks)
2. Resolved Jira tickets with matching symptoms
3. Recent Slack threads with decisions

Do not fetch every search result.

---

## Step 4: Synthesize results

### Structure

```markdown
## Answer
<Direct answer first>

## Details
<Organized by topic, not by source>

## Sources
- [Jira ENG-123](url) — what this contributed
- [Box: runbook.pdf](url) — what this contributed
- [GitHub PR #456](url) — what this contributed
- [Slack #incidents, 2026-03-10](link) — what this contributed

## Gaps
<Sources checked but returned nothing relevant>
```

### Synthesis rules

- Lead with the direct answer, then provide detail.
- Organize by topic (e.g. "Root cause", "Fix applied", "Prevention") — not by source.
- Note conflicts between sources explicitly.
- Label inferences: "Based on similar ticket ENG-100, it is likely that..."
- Never present inference as fact.

---

## Step 5: Handle missing MCP servers

If a source's MCP is unavailable:

```markdown
**Unavailable source:** Slack MCP is not connected. Answer is based on Jira, Box, and Git only.
```

Continue with available sources. Do not skip the entire query because one source failed.

---

## Tool reference

| Source | Primary tools | Notes |
|--------|---------------|-------|
| Jira | `search`, `searchJiraIssuesUsingJql`, `getJiraIssue`, `getConfluencePage` | Use `cloud_id` from sources.yaml |
| Box | `search`, `ai_qa_*`, `get_file_content`, `get_file_details` | Scope to configured folders; prefer Box AI |
| Git | Local file read/grep, GitHub MCP search | Local `docs/` + remote PRs/issues |
| Slack | Slack MCP search/read | Scope to configured channel IDs |

For Box-specific workflows, read the Box skill (`box:box`) when Box tools are involved.

For Atlassian-specific patterns, follow the `search-company-knowledge` skill patterns for Jira/Confluence search and citation.
