# Sample local knowledge document

This file is for smoke-testing local git-backed search in the knowledgebase subagent.

## Test incident: checkout timeout (ENG-TEST-001)

**Problem:** Checkout API returned 504 Gateway Timeout under load after deploy v2.3.1 on 2026-03-10.

**Root cause:** Redis connection pool exhausted due to missing `max_connections` config.

**Fix:** Increased pool size from 10 to 50 in `config/redis.yml`. Deployed in PR #456.

**Related Jira:** ENG-TEST-001 (placeholder — replace with a real ticket for live testing)

**Prevention:** Added connection pool monitoring alert in Datadog.
