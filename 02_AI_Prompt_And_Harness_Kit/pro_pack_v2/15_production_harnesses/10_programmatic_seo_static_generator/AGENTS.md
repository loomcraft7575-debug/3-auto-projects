# 10_programmatic_seo_static_generator — Production Agent Memory Harness

## 1. Architecture & Stack
- **Target Stack:** Static HTML Programmatic SEO Builder + Auto Sitemap
- **Compatible Agents:** Claude Code (`CLAUDE.md`), Google Antigravity (`AGENTS.md`), Cursor (`.cursorrules`), OpenCode, OpenAI Codex.

## 2. Boot & Context-Recovery Protocol
1. Read `harness/feature_list.json` and `harness/progress_ledger.json` BEFORE reading or modifying source files.
2. Run `git status` and `git log -n 5 --oneline` to inspect the previous session's exact stopping point.
3. Select ONLY ONE unverified feature (`"passed": false`), implement it cleanly, and capture concrete verification proof under `evidence/`.

## 3. Mandatory Verification Checks for This Stack
- [ ] Every generated page has unique <title>, meta description, canonical, and JSON-LD
- [ ] sitemap.xml and robots.txt pass XML schema check
- [ ] Zero broken internal links across entire build dir

## 4. Handoff Contract
Never claim a task is complete in prose unless `python ../../tools/verify_harness.py` exits with code `0`.
