# 03_chrome_extension_mv3 — Production Agent Memory Harness

## 1. Architecture & Stack
- **Target Stack:** Chrome Extension Manifest V3 + Service Worker + Content Script
- **Compatible Agents:** Claude Code (`CLAUDE.md`), Google Antigravity (`AGENTS.md`), Cursor (`.cursorrules`), OpenCode, OpenAI Codex.

## 2. Boot & Context-Recovery Protocol
1. Read `harness/feature_list.json` and `harness/progress_ledger.json` BEFORE reading or modifying source files.
2. Run `git status` and `git log -n 5 --oneline` to inspect the previous session's exact stopping point.
3. Select ONLY ONE unverified feature (`"passed": false`), implement it cleanly, and capture concrete verification proof under `evidence/`.

## 3. Mandatory Verification Checks for This Stack
- [ ] Manifest V3 passes chrome://extensions Load Unpacked with 0 warnings
- [ ] Background service worker survives idle unload & restores chrome.storage.local
- [ ] External license check degrades gracefully offline

## 4. Handoff Contract
Never claim a task is complete in prose unless `python ../../tools/verify_harness.py` exits with code `0`.
