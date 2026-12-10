# 04_cloudflare_workers_hono — Production Agent Memory Harness

## 1. Architecture & Stack
- **Target Stack:** Cloudflare Workers + Hono + D1 SQL + Cron Triggers
- **Compatible Agents:** Claude Code (`CLAUDE.md`), Google Antigravity (`AGENTS.md`), Cursor (`.cursorrules`), OpenCode, OpenAI Codex.

## 2. Boot & Context-Recovery Protocol
1. Read `harness/feature_list.json` and `harness/progress_ledger.json` BEFORE reading or modifying source files.
2. Run `git status` and `git log -n 5 --oneline` to inspect the previous session's exact stopping point.
3. Select ONLY ONE unverified feature (`"passed": false`), implement it cleanly, and capture concrete verification proof under `evidence/`.

## 3. Mandatory Verification Checks for This Stack
- [ ] Wrangler local dev & D1 migrations run idempotently
- [ ] Scheduled cron handler writes audit row under 50ms CPU limit
- [ ] CORS & auth bearer middleware reject malformed tokens

## 4. Handoff Contract
Never claim a task is complete in prose unless `python ../../tools/verify_harness.py` exits with code `0`.
