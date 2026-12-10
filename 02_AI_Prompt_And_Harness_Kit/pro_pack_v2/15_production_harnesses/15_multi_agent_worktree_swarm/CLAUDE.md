# 15_multi_agent_worktree_swarm — Production Agent Memory Harness

## 1. Architecture & Stack
- **Target Stack:** Parallel Multi-Agent Git Worktree Swarm Coordinator
- **Compatible Agents:** Claude Code (`CLAUDE.md`), Google Antigravity (`AGENTS.md`), Cursor (`.cursorrules`), OpenCode, OpenAI Codex.

## 2. Boot & Context-Recovery Protocol
1. Read `harness/feature_list.json` and `harness/progress_ledger.json` BEFORE reading or modifying source files.
2. Run `git status` and `git log -n 5 --oneline` to inspect the previous session's exact stopping point.
3. Select ONLY ONE unverified feature (`"passed": false`), implement it cleanly, and capture concrete verification proof under `evidence/`.

## 3. Mandatory Verification Checks for This Stack
- [ ] Each subagent operates in isolated git worktree branch
- [ ] File-lock registry blocks overlapping edits across sibling worktrees
- [ ] Coordinator merges only after verify_harness.py exits 0

## 4. Handoff Contract
Never claim a task is complete in prose unless `python ../../tools/verify_harness.py` exits with code `0`.
