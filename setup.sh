#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "$0")" && pwd)"
cd "$ROOT"

echo "==> Installing MCP config"
mkdir -p .cursor
cp -f mcp.json.example .cursor/mcp.json
echo "    Created .cursor/mcp.json"

echo "==> Initializing git (if needed)"
if [ ! -d .git ]; then
  git init
fi

echo ""
echo "Setup complete. Next steps:"
echo "  1. Edit sources.yaml with your Box, Jira, Slack, and Git IDs"
echo "  2. Open this folder in Cursor (File -> Open Folder)"
echo "  3. Reload window and authenticate MCP servers"
echo "  4. Ask: Use the knowledgebase subagent to look up ENG-12345"
