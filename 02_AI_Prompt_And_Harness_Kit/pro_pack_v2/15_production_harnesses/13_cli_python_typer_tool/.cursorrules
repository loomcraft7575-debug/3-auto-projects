# 13_cli_python_typer_tool — Production Agent Memory Harness

## 1. Architecture & Stack
- **Target Stack:** Cross-Platform CLI Package (Python + Typer/Argparse + Rich Output)
- **Compatible Agents:** Claude Code (`CLAUDE.md`), Google Antigravity (`AGENTS.md`), Cursor (`.cursorrules`), OpenCode, OpenAI Codex.

## 2. Boot & Context-Recovery Protocol
1. Read `harness/feature_list.json` and `harness/progress_ledger.json` BEFORE reading or modifying source files.
2. Run `git status` and `git log -n 5 --oneline` to inspect the previous session's exact stopping point.
3. Select ONLY ONE unverified feature (`"passed": false`), implement it cleanly, and capture concrete verification proof under `evidence/`.

## 3. Mandatory Verification Checks for This Stack
- [ ] --json flag emits strict machine-parseable JSON output
- [ ] Non-zero exit codes map distinctly to validation vs network errors
- [ ] Works identically on Windows PowerShell & Linux bash

## 4. Handoff Contract
Never claim a task is complete in prose unless `python ../../tools/verify_harness.py` exits with code `0`.
