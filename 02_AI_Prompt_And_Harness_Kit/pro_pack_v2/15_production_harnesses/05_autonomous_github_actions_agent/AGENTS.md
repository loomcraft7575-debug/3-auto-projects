# 05_autonomous_github_actions_agent — Production Agent Memory Harness

## 1. Architecture & Stack
- **Target Stack:** 24/7 Serverless Python Agent on GitHub Actions Cron
- **Compatible Agents:** Claude Code (`CLAUDE.md`), Google Antigravity (`AGENTS.md`), Cursor (`.cursorrules`), OpenCode, OpenAI Codex.

## 2. Boot & Context-Recovery Protocol
1. Read `harness/feature_list.json` and `harness/progress_ledger.json` BEFORE reading or modifying source files.
2. Run `git status` and `git log -n 5 --oneline` to inspect the previous session's exact stopping point.
3. Select ONLY ONE unverified feature (`"passed": false`), implement it cleanly, and capture concrete verification proof under `evidence/`.

## 3. Mandatory Verification Checks for This Stack
- [ ] Concurrency lock prevents overlapping git push race conditions
- [ ] Ephemeral runner commits updated state JSON atomically
- [ ] External API timeout falls back cleanly without crashing workflow

## 4. Handoff Contract
Never claim a task is complete in prose unless `python ../../tools/verify_harness.py` exits with code `0`.
