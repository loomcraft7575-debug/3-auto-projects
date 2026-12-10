# AgentHarness Pro Multi-Agent Memory Pack (v2.0) — Complete Engineering Manual

## Contents of This Commercial Package
- `15_production_harnesses/` — **15 Full Stack Directories**, each pre-configured with `AGENTS.md` (Google Antigravity / OpenCode / Codex), `CLAUDE.md` (Claude Code), `.cursorrules` (Cursor IDE), and `harness/feature_list.json` (Default-FAIL JSON verification ledger).
- `tools/worktree_swarm_lock.py` — Parallel Git worktree spawner & file-path collision lock manager (`acquire`, `release`, `spawn`).
- `tools/verify_harness.py` — Strict CI & pre-commit completion gate enforcing physical evidence files (`>=32 bytes`) before any agent can declare completion.
- `cloud_loops/autonomous_24x7_template.yml` — Concurrency-safe GitHub Actions 4-hour cron workflow with `git pull --rebase` protection.

## Quickstart (60 Seconds)
1. Copy the matching stack folder from `15_production_harnesses/<your-stack>/` into your repository root.
2. Copy `tools/verify_harness.py` and `tools/worktree_swarm_lock.py` into your `scripts/` or `tools/` folder.
3. Start Claude Code, Antigravity (`agy`), or Cursor — it automatically reads `AGENTS.md` / `CLAUDE.md` / `.cursorrules` on boot!
