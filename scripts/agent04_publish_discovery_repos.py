#!/usr/bin/env python3
"""
Agent-04 (Traffic, SEO & Open-Source Growth Engine — v2.1 Non-Stop Edition):
1. Deploys & maintains 4 public GitHub Template Discovery Repositories (`is_template: true`, MIT License,
   20 max searchable GitHub Topics each, working Python/HTML open-core utilities, and Releases).
2. Optimizes the main repository (`3-auto-projects`) with 20 GitHub Topics, homepage URL, and description.
3. Publishes & idempotently updates 3 high-search Public GitHub Gists (`CLAUDE.md/.cursorrules`,
   24/7 GitHub Actions AI Agent Cron YAML, and ATS Single-Column Resume Template).
4. Pulls real 14-day GitHub Traffic Views, Unique Visitors, Clones, Referrers, Stars & Forks across all 5 repos
   and persists verified telemetry to `agents_hq/state/agent04_growth_state.json` & `evidence/agent04_traffic_telemetry.json`.
"""
import base64
import json
import os
import subprocess
import urllib.error
import urllib.request
from datetime import datetime, timezone

OWNER = "loomcraft7575-debug"
MAIN_REPO = "3-auto-projects"
BASE_WEB = f"https://{OWNER}.github.io/{MAIN_REPO}"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STATE_PATH = os.path.join(ROOT, "agents_hq", "state", "agent04_growth_state.json")
EVIDENCE_PATH = os.path.join(ROOT, "evidence", "agent04_traffic_telemetry.json")
GH_EXE = r"C:\Users\Ahmed\AppData\Local\Microsoft\WinGet\Packages\GitHub.cli_Microsoft.Winget.Source_8wekyb3d8bbwe\bin\gh.exe"

MIT_LICENSE = """MIT License

Copyright (c) 2026 Simple Work Tools Studio

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT.
"""


def utc_now():
    return datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")


def read_json(path, default):
    if os.path.exists(path):
        try:
            with open(path, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception:
            return default
    return default


def write_json(path, obj):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(obj, f, indent=2, ensure_ascii=False)


def get_token():
    tok = os.environ.get("GH_PAT", "").strip()
    if tok:
        return tok
    if os.path.exists(GH_EXE):
        try:
            return subprocess.check_output([GH_EXE, "auth", "token"], text=True).strip()
        except Exception:
            pass
    return os.environ.get("GITHUB_TOKEN", "").strip()


def api(method, path, token, payload=None):
    data = json.dumps(payload).encode("utf-8") if payload is not None else None
    headers = {
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28",
        "User-Agent": "Agent04-TrafficGrowthEngine/2.1",
        "Content-Type": "application/json",
    }
    if token:
        headers["Authorization"] = f"Bearer {token}"
    req = urllib.request.Request(
        f"https://api.github.com{path}",
        data=data,
        method=method,
        headers=headers,
    )
    try:
        with urllib.request.urlopen(req, timeout=25) as r:
            raw = r.read().decode("utf-8")
            return r.status, (json.loads(raw) if raw else {})
    except urllib.error.HTTPError as e:
        raw = e.read().decode("utf-8", errors="replace")
        try:
            return e.code, json.loads(raw)
        except Exception:
            return e.code, {"raw": raw}
    except Exception as ex:
        return 0, {"error": str(ex)}


def upsert_file(repo, path, content_str, message, token):
    st, existing = api("GET", f"/repos/{OWNER}/{repo}/contents/{path}", token)
    encoded_bytes = content_str.encode("utf-8")
    if st == 200 and isinstance(existing, dict) and existing.get("content"):
        try:
            remote_raw = base64.b64decode(existing["content"])
            if remote_raw == encoded_bytes:
                return 200
        except Exception:
            pass
    payload = {
        "message": message,
        "content": base64.b64encode(encoded_bytes).decode("ascii"),
    }
    if st == 200 and isinstance(existing, dict) and existing.get("sha"):
        payload["sha"] = existing["sha"]
    ust, _ = api("PUT", f"/repos/{OWNER}/{repo}/contents/{path}", token, payload)
    print(f"  FILE {repo}/{path} -> HTTP {ust}", flush=True)
    return ust


def deploy_discovery_repo(spec, token):
    name = spec["name"]
    st, _ = api("GET", f"/repos/{OWNER}/{name}", token)
    repo_meta = {
        "name": name,
        "description": spec["description"],
        "homepage": spec["homepage"],
        "private": False,
        "has_issues": True,
        "is_template": True,
    }
    if st == 404:
        cst, _ = api("POST", "/user/repos", token, repo_meta)
        print(f"CREATE REPO {name} -> HTTP {cst}", flush=True)
    elif st == 200:
        pst, _ = api(
            "PATCH",
            f"/repos/{OWNER}/{name}",
            token,
            {
                "description": spec["description"],
                "homepage": spec["homepage"],
                "is_template": True,
                "has_issues": True,
            },
        )
        print(f"SYNC META {name} (is_template=True) -> HTTP {pst}", flush=True)

    files_with_license = dict(spec["files"])
    files_with_license.setdefault("LICENSE", MIT_LICENSE)
    for path, content in files_with_license.items():
        upsert_file(name, path, content, f"feat(open-core): sync {path} (v2.1)", token)

    tst, _ = api("PUT", f"/repos/{OWNER}/{name}/topics", token, {"names": spec["topics"][:20]})
    print(f"  TOPICS {name} ({len(spec['topics'][:20])} tags) -> HTTP {tst}", flush=True)

    tag = spec.get("release_tag", "v2.1.0")
    rst, _ = api("GET", f"/repos/{OWNER}/{name}/releases/tags/{tag}", token)
    if rst == 404:
        rel_st, _ = api(
            "POST",
            f"/repos/{OWNER}/{name}/releases",
            token,
            {
                "tag_name": tag,
                "name": spec["release_title"],
                "body": spec["release_notes"],
                "draft": False,
                "prerelease": False,
            },
        )
        print(f"  RELEASE {tag} {name} -> HTTP {rel_st}", flush=True)


def configure_main_repo_metadata(token):
    main_topics = [
        "ai-agents", "claude-code", "cursorrules", "agents-md", "autonomous-agents",
        "ats-resume", "resume-scanner", "invoice-generator", "freelancer-tools",
        "whatsapp-booking", "qr-menu", "landing-page-template", "arabic-rtl",
        "github-actions", "mcp", "vibe-coding", "developer-tools", "open-source",
        "python", "javascript",
    ]
    api(
        "PATCH",
        f"/repos/{OWNER}/{MAIN_REPO}",
        token,
        {
            "description": "Free client-side ATS Resume & PDF Invoice Engine, Default-FAIL AI Agent Memory Harness Compiler, & Bilingual WhatsApp Booking Funnels.",
            "homepage": f"{BASE_WEB}/",
        },
    )
    tst, _ = api("PUT", f"/repos/{OWNER}/{MAIN_REPO}/topics", token, {"names": main_topics})
    print(f"MAIN REPO TOPICS ({len(main_topics)} tags) -> HTTP {tst}", flush=True)


def sync_public_discovery_gists(token, state):
    gist_specs = [
        {
            "key": "claude_cursor_harness_gist",
            "description": "Unified CLAUDE.md + AGENTS.md + .cursorrules Default-FAIL Memory Harness Starter (Free Compiler: https://loomcraft7575-debug.github.io/3-auto-projects/agent-harness/)",
            "files": {
                "AGENTS.md": {
                    "content": (
                        "# Project Memory & Default-FAIL Verification Harness\n\n"
                        "Compatible with **Claude Code (`CLAUDE.md`), Google Antigravity, Cursor (`.cursorrules`), OpenCode & Codex**.\n\n"
                        "1. **Boot Sequence:** Read `harness/feature_list.json` before editing any code.\n"
                        "2. **Default-FAIL Rule:** Every feature starts as `\"passed\": false`. Never mark `true` without saving physical proof (HTTP 200 JSON, test log, or screenshot) under `evidence/`.\n"
                        "3. **Gate Check:** Run `python verify_harness.py` before ending any session.\n\n"
                        "---\n"
                        "- Free Interactive Harness Compiler: https://loomcraft7575-debug.github.io/3-auto-projects/agent-harness/\n"
                        "- Complete 15-Stack Pro Pack (64 Files + Git Worktree Multi-Agent Lock Manager — $9): https://payhip.com/b/FHYM2\n"
                    )
                },
                "feature_list.json": {
                    "content": json.dumps(
                        {
                            "schema_version": "2.1.0",
                            "features": [
                                {
                                    "id": "FEAT-01",
                                    "description": "Primary API / UI workflow verified end-to-end with physical artifact",
                                    "passed": False,
                                    "evidence_path": "evidence/feat01_proof.json",
                                }
                            ],
                        },
                        indent=2,
                    )
                },
            },
        },
        {
            "key": "github_actions_24x7_agent_gist",
            "description": "Run 24/7 Serverless Autonomous AI Agent Loops on GitHub Actions for $0/Month (Guide: https://loomcraft7575-debug.github.io/3-auto-projects/guides/run-24x7-autonomous-ai-agents-github-actions-free.html)",
            "files": {
                "autonomous_agent_24x7.yml": {
                    "content": (
                        "# Free 24/7 Serverless AI Agent Loop on GitHub Actions ($0/month)\n"
                        "# Full Guide & Starter Generator: https://loomcraft7575-debug.github.io/3-auto-projects/agent-harness/\n"
                        "name: 24x7 Autonomous AI Agent Loop\n"
                        "on:\n"
                        "  schedule:\n"
                        "    - cron: '15 */4 * * *'\n"
                        "  workflow_dispatch:\n"
                        "permissions:\n"
                        "  contents: write\n"
                        "  models: read\n"
                        "concurrency:\n"
                        "  group: autonomous-agent-state\n"
                        "  cancel-in-progress: false\n"
                        "jobs:\n"
                        "  agent-tick:\n"
                        "    runs-on: ubuntu-latest\n"
                        "    steps:\n"
                        "      - uses: actions/checkout@v4\n"
                        "      - uses: actions/setup-python@v5\n"
                        "        with:\n"
                        "          python-version: '3.11'\n"
                        "      - name: Run Stateless Sense -> Act -> Verify Tick\n"
                        "        env:\n"
                        "          GITHUB_TOKEN: ${{ secrets.GITHUB_TOKEN }}\n"
                        "        run: python scripts/agent_tick.py\n"
                        "      - name: Commit State Delta Safely\n"
                        "        run: |\n"
                        "          git config user.name 'Autonomous Agent'\n"
                        "          git config user.email 'agent@users.noreply.github.com'\n"
                        "          git add harness/ evidence/\n"
                        "          git diff --cached --quiet || (git commit -m 'chore(agent): state tick [skip ci]' && git pull --rebase origin main && git push)\n"
                    )
                }
            },
        },
        {
            "key": "ats_single_column_resume_gist",
            "description": "ATS-Proof Single-Column Resume Template & Compound Keyword Formula (Free Live Scanner & PDF Invoice Maker: https://loomcraft7575-debug.github.io/3-auto-projects/career-engine/)",
            "files": {
                "ats_single_column_resume_template.md": {
                    "content": (
                        "# [FULL NAME]\n"
                        "**[Target Role Title Matching Job Posting]** | [City / Remote] | [Email] | [LinkedIn URL]\n\n"
                        "## PROFESSIONAL SUMMARY\n"
                        "Results-driven [Target Role] with [X]+ years of experience in **[Compound Keyword 1]**, **[Compound Keyword 2]**, and **[System / Tool]**. Proven track record delivering measurable efficiency and revenue outcomes.\n\n"
                        "## CORE COMPETENCIES (Dual Full-Term + Acronym ATS Format)\n"
                        "- **Technical & Analytics:** Python, SQL, Power BI, Data Analysis, REST APIs, Process Optimization\n"
                        "- **Operations & Delivery:** Project Management, Key Performance Indicators (KPIs), Customer Relationship Management (CRM), Agile Workflows\n\n"
                        "## PROFESSIONAL EXPERIENCE\n"
                        "### [Company Name] — [Job Title] ([MM/YYYY] – Present)\n"
                        "- Automated **[Specific Workflow/Keyword]** using **[Tool/Skill]**, reducing manual turnaround time by **42%** across **15+** weekly deliverables.\n\n"
                        "---\n"
                        "- Scan your resume free against any full job posting (100% private in-browser): https://loomcraft7575-debug.github.io/3-auto-projects/career-engine/\n"
                        "- Free $0 Starter Kit: https://payhip.com/b/6E3dC | Complete 12-Template Master Bundle ($7): https://payhip.com/b/NSgyG\n"
                    )
                }
            },
        },
    ]

    known_gists = state.setdefault("public_gists", {})
    published = []
    for gs in gist_specs:
        existing_id = (known_gists.get(gs["key"]) or {}).get("id")
        payload = {"description": gs["description"], "public": True, "files": gs["files"]}
        if existing_id:
            st, gobj = api("PATCH", f"/gists/{existing_id}", token, payload)
            if st == 404:
                existing_id = None
        if not existing_id:
            st, gobj = api("POST", "/gists", token, payload)
        if st in (200, 201) and isinstance(gobj, dict) and gobj.get("id"):
            entry = {
                "key": gs["key"],
                "id": gobj["id"],
                "url": gobj.get("html_url"),
                "description": gs["description"][:140],
                "updated_utc": utc_now(),
            }
            known_gists[gs["key"]] = entry
            published.append(entry)
            print(f"  GIST {gs['key']} -> {gobj.get('html_url')}", flush=True)
    return published


def collect_live_github_traffic(repos, token):
    telemetry = []
    tot_views = 0
    tot_uniques = 0
    tot_clones = 0
    tot_stars = 0
    tot_forks = 0

    for rname in repos:
        st, rmeta = api("GET", f"/repos/{OWNER}/{rname}", token)
        if st != 200:
            continue
        vst, vdata = api("GET", f"/repos/{OWNER}/{rname}/traffic/views", token)
        cst, cdata = api("GET", f"/repos/{OWNER}/{rname}/traffic/clones", token)
        ref_st, ref_data = api("GET", f"/repos/{OWNER}/{rname}/traffic/popular/referrers", token)

        views_14d = vdata.get("count", 0) if vst == 200 and isinstance(vdata, dict) else 0
        uniques_14d = vdata.get("uniques", 0) if vst == 200 and isinstance(vdata, dict) else 0
        clones_14d = cdata.get("count", 0) if cst == 200 and isinstance(cdata, dict) else 0
        clone_uniques = cdata.get("uniques", 0) if cst == 200 and isinstance(cdata, dict) else 0
        referrers = [
            {"referrer": x.get("referrer"), "views": x.get("count", 0), "uniques": x.get("uniques", 0)}
            for x in (ref_data if ref_st == 200 and isinstance(ref_data, list) else [])[:5]
        ]
        stars = rmeta.get("stargazers_count", 0)
        forks = rmeta.get("forks_count", 0)
        topics = rmeta.get("topics") or []

        tot_views += views_14d
        tot_uniques += uniques_14d
        tot_clones += clones_14d
        tot_stars += stars
        tot_forks += forks

        telemetry.append({
            "repo": rname,
            "url": rmeta.get("html_url"),
            "is_template": bool(rmeta.get("is_template")),
            "stars": stars,
            "forks": forks,
            "views_14d": views_14d,
            "unique_visitors_14d": uniques_14d,
            "clones_14d": clones_14d,
            "unique_cloners_14d": clone_uniques,
            "top_referrers": referrers,
            "topics_count": len(topics),
            "topics": topics,
        })

    return {
        "captured_utc": utc_now(),
        "totals": {
            "repos_monitored": len(telemetry),
            "views_14d": tot_views,
            "unique_visitors_14d": tot_uniques,
            "clones_14d": tot_clones,
            "stars": tot_stars,
            "forks": tot_forks,
        },
        "repositories": telemetry,
    }


def get_discovery_repo_specs():
    repo1 = {
        "name": "claude-cursor-agent-harness",
        "description": "Anthropic-pattern Default-FAIL persistent memory harness & physical evidence verifier for Claude Code, Google Antigravity, Cursor (.cursorrules), OpenCode & Codex.",
        "homepage": f"{BASE_WEB}/agent-harness/",
        "topics": [
            "claude-code", "cursorrules", "cursor-ai", "ai-agents", "agents-md",
            "mcp", "llm-memory", "autonomous-agents", "codex", "opencode",
            "prompt-engineering", "developer-tools", "github-actions", "agentic-workflow",
            "python", "vibe-coding", "anthropic", "claude", "llm", "ai-coding",
        ],
        "release_tag": "v2.1.0",
        "release_title": "v2.1.0 — GitHub Template + Default-FAIL Agent Memory Harness & Verifier",
        "release_notes": (
            f"Click **Use this template** or launch the free in-browser harness compiler: {BASE_WEB}/agent-harness/\n\n"
            "Need all **15 pre-built production tech-stack harnesses (64 files) + Multi-Agent Git Worktree Lock Manager**? "
            "Grab AgentHarness Pro Pack ($9 one-time): https://payhip.com/b/FHYM2"
        ),
        "files": {
            "README.md": f"""# 🧠 Default-FAIL Persistent Memory Harness (`CLAUDE.md` / `AGENTS.md` / `.cursorrules`)

[![License: MIT](https://img.shields.io/badge/License-MIT-emerald.svg)](LICENSE)
[![Free Browser Compiler](https://img.shields.io/badge/Live_Tool-Free_Harness_Compiler-6366f1)]({BASE_WEB}/agent-harness/)
[![Template Repo](https://img.shields.io/badge/GitHub-Use_This_Template-0ea5e9)](https://github.com/{OWNER}/claude-cursor-agent-harness/generate)

Stop long-running AI coding agents (**Claude Code, Google Antigravity, Cursor, OpenCode, Codex**) from losing architectural context across compactions or declaring victory before endpoints and tests physically pass.

👉 **[Launch Free In-Browser Harness Compiler (Zero Sign-Up)]({BASE_WEB}/agent-harness/)**
📚 **[Read Full Engineering Blueprint: Default-FAIL JSON Memory Gates]({BASE_WEB}/guides/anthropic-default-fail-agent-memory-harness.html)**

---

## Why Single-File `.cursorrules` Fail After 30 Minutes
Loose Markdown checklists get ignored or prematurely checked off when context compacts. Following **Anthropic's Long-Running Agent Harness pattern**, every feature lives inside a structured JSON ledger (`harness/feature_list.json`) initialized to `"passed": false` and gated by a physical disk-evidence verifier (`verify_harness.py`).

## Quick Start (Click "Use this template" or Clone)
```bash
git clone https://github.com/{OWNER}/claude-cursor-agent-harness.git
cd claude-cursor-agent-harness
python verify_harness.py harness/feature_list.json
```
Exits `1` and blocks premature completion unless every feature has a verified physical artifact (`>= 32 bytes`) on disk.

## Included Open-Core Starter Files
- `AGENTS.md` & `CLAUDE.md` — Dual-boot architectural memory contract
- `.cursorrules` — Cursor IDE enforcement mirror
- `harness/feature_list.json` — Default-FAIL verification ledger
- `verify_harness.py` — Zero-dependency Python CI/pre-commit evidence gate

---

## 🚀 Need All 15 Tech-Stack Harnesses + Multi-Agent Git Worktree Lock Manager?
Save 6+ hours of boilerplate setup with **AgentHarness Pro Pack v2.0 (64 Ready-to-Use Files — $9 One-Time)**:
- **15 Complete Stack Directories** (`Next.js 15 + Supabase RLS`, `FastAPI`, `Cloudflare Workers`, `MCP Server TypeScript`, `Chrome Extension MV3`, `Playwright Scraper`, `24/7 GitHub Actions Agent`, and 8 more).
- **`worktree_swarm_lock.py`**: Run 3–5 parallel agents across Git worktrees with zero merge collisions.
- **Concurrency-Safe 24/7 GitHub Actions Serverless Loop**.

👉 **[Inspect All 64 Files Live]({BASE_WEB}/agent-harness/)** | ⚡ **[Instant ZIP Download ($9 USD via Payhip)](https://payhip.com/b/FHYM2)**
""",
            "verify_harness.py": """#!/usr/bin/env python3
\"\"\"Strict Default-FAIL Physical Evidence Verifier for AI Coding Agents.\"\"\"
import json
import os
import sys


def verify(path="harness/feature_list.json", min_bytes=32):
    if not os.path.exists(path):
        print(f"ERROR: Missing {path}")
        sys.exit(1)
    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)
    failed = []
    for feat in data.get("features", []):
        ev = feat.get("evidence_path")
        if not feat.get("passed") or not ev or not os.path.exists(ev) or os.path.getsize(ev) < min_bytes:
            failed.append(feat.get("id", "UNKNOWN"))
    if failed:
        print("BLOCKED — Unverified features:", ", ".join(failed))
        sys.exit(1)
    print(f"OK — All {len(data.get('features', []))} features verified with physical evidence.")


if __name__ == "__main__":
    verify(sys.argv[1] if len(sys.argv) > 1 else "harness/feature_list.json")
""",
            "AGENTS.md": (
                "# Unified AI Agent Memory Contract (`AGENTS.md`)\n\n"
                "1. **Boot Sequence:** Always inspect `harness/feature_list.json` before modifying files.\n"
                "2. **Default-FAIL Verification:** Never flip `\"passed\": true` without saving real verification output under `evidence/`.\n"
                "3. **Session Exit Gate:** Execute `python verify_harness.py` to confirm physical proof.\n"
            ),
            "CLAUDE.md": (
                "# Claude Code Persistent Harness (`CLAUDE.md`)\n\n"
                "Follow all invariants in `AGENTS.md` and gate every deliverable through `python verify_harness.py harness/feature_list.json`.\n"
            ),
            ".cursorrules": (
                "Always read AGENTS.md and harness/feature_list.json first. Never claim a task is complete until verify_harness.py exits 0 with physical evidence on disk.\n"
            ),
            "harness/feature_list.json": json.dumps(
                {
                    "schema_version": "2.1.0",
                    "features": [
                        {
                            "id": "CORE-SMOKE-01",
                            "description": "Replace with your first end-to-end verified feature",
                            "passed": False,
                            "evidence_path": "evidence/smoke_01.json",
                        }
                    ],
                },
                indent=2,
            ),
        },
    }

    repo2 = {
        "name": "claude-md-cursorrules-patterns",
        "description": "Copy-pasteable CLAUDE.md, AGENTS.md & .cursorrules multi-agent rulesets + MCP tool verification gates for Next.js, FastAPI, Python & TypeScript.",
        "homepage": f"{BASE_WEB}/guides/",
        "topics": [
            "cursorrules", "claude-code", "agents-md", "mcp", "mcp-server",
            "cursor-ai", "ai-agents", "claude", "vibe-coding", "nextjs",
            "fastapi", "typescript", "python", "prompt-engineering", "codex",
            "opencode", "git-worktree", "developer-tools", "llm", "agentic-ai",
        ],
        "release_tag": "v2.1.0",
        "release_title": "v2.1.0 — Unified CLAUDE.md, AGENTS.md & .cursorrules Stack Blueprints",
        "release_notes": (
            f"Browse 10 free engineering guides: {BASE_WEB}/guides/\n"
            f"Compile custom starter files in 10s: {BASE_WEB}/agent-harness/\n"
            "Unlock all 15 complete stack harnesses (64 files — $9): https://payhip.com/b/FHYM2"
        ),
        "files": {
            "README.md": f"""# 📐 Production `CLAUDE.md`, `AGENTS.md` & `.cursorrules` Architecture Patterns

[![License: MIT](https://img.shields.io/badge/License-MIT-emerald.svg)](LICENSE)
[![10 Free Guides](https://img.shields.io/badge/Engineering_Guides-10_Free_Blueprints-38bdf8)]({BASE_WEB}/guides/)

Practical, battle-tested rule blueprints that keep **Claude Code, Google Antigravity, Cursor, OpenCode, and Codex** aligned across multi-hour coding sessions and parallel Git worktrees.

👉 **[Interactive Free Compiler (`AGENTS.md` + `feature_list.json` + Cron YAML)]({BASE_WEB}/agent-harness/)**
📚 **[Read All 10 Engineering & Automation Guides]({BASE_WEB}/guides/)**

---

## Included Open-Core Blueprints & Sync CLI
Run `python sync_agent_rules.py` in any repository to mirror a single `AGENTS.md` source-of-truth cleanly across `CLAUDE.md` and `.cursorrules` so switching coding agents mid-sprint never drops rules!

```bash
python sync_agent_rules.py
```

## Deep-Dive Engineering Guides
1. [How to Stop Claude Code & Antigravity From Losing Context (Default-FAIL JSON Harness)]({BASE_WEB}/guides/anthropic-default-fail-agent-memory-harness.html)
2. [Unified `AGENTS.md` + `CLAUDE.md` + `.cursorrules` Setup for Multi-Model Vibe Coding]({BASE_WEB}/guides/cursorrules-agents-md-claude-md-unified-setup.html)
3. [Running 3–5 Parallel AI Coding Agents With Git Worktrees Without Merge Collisions]({BASE_WEB}/guides/parallel-ai-coding-agents-git-worktree-locks.html)
4. [MCP Server Security & Default-FAIL Verification Gates]({BASE_WEB}/guides/mcp-server-security-hitl-verification-gates.html)
5. [Running 24/7 Serverless AI Agent Loops on GitHub Actions for $0/Month]({BASE_WEB}/guides/run-24x7-autonomous-ai-agents-github-actions-free.html)

---

## ⚡ Grab the Complete 15-Stack Pro Pack (64 Files — $9 One-Time)
Includes ready-to-drop directories for **Next.js 15 + Supabase RLS, FastAPI, Cloudflare Workers, MCP Server TypeScript, Chrome Extension MV3, Playwright Scraper, Electron, Rust CLI, Go Microservice**, plus `worktree_swarm_lock.py`:
👉 **[Preview All 64 Files]({BASE_WEB}/agent-harness/)** | **[Instant Download ($9 via Payhip)](https://payhip.com/b/FHYM2)**
""",
            "sync_agent_rules.py": """#!/usr/bin/env python3
\"\"\"Mirror AGENTS.md invariants cleanly to CLAUDE.md and .cursorrules.\"\"\"
import os
import sys

 HEADER = "# AUTO-SYNCED FROM AGENTS.md — Edit AGENTS.md as single source of truth\\n\\n"


def sync(root="."):
    src = os.path.join(root, "AGENTS.md")
    if not os.path.exists(src):
        print("Missing AGENTS.md in", os.path.abspath(root))
        sys.exit(1)
    with open(src, "r", encoding="utf-8") as f:
        body = f.read()
    for target in ("CLAUDE.md", ".cursorrules"):
        out = os.path.join(root, target)
        with open(out, "w", encoding="utf-8") as f:
            f.write(HEADER + body)
        print(f"Synced -> {target} ({len(body)} bytes)")


if __name__ == "__main__":
    sync(sys.argv[1] if len(sys.argv) > 1 else ".")
""".replace("\n HEADER =", "\nHEADER ="),
            "patterns/nextjs_supabase_rls_AGENTS.md": (
                "# Next.js + Supabase RLS Agent Invariants\n\n"
                "- Never query Supabase tables from client components without verifying Row Level Security (RLS) policies for `anon` vs `authenticated` roles.\n"
                "- Save physical SQL/HTTP policy test output to `evidence/rls_audit.json` before marking database features passed.\n"
            ),
            "patterns/mcp_server_typescript_AGENTS.md": (
                "# MCP Server TypeScript Agent Invariants\n\n"
                "- Validate every tool input schema strictly and never expose unrestricted shell or filesystem paths outside allowed roots.\n"
                "- Verify JSON-RPC stdio/HTTP responses against malformed payloads before marking tools passed.\n"
            ),
        },
    }

    repo3 = {
        "name": "free-ats-resume-invoice-scanner",
        "description": "100% client-side & CLI Full-Text Compound-Keyword ATS Resume Scanner + Free Watermark-Free A4 PDF Freelancer Invoice Generator (English & RTL Arabic).",
        "homepage": f"{BASE_WEB}/career-engine/",
        "topics": [
            "ats-resume", "resume-template", "resume-scanner", "invoice-generator",
            "freelancer-tools", "career-development", "cv-template", "job-search",
            "applicant-tracking-system", "pdf-invoice", "open-source", "arabic-rtl",
            "javascript", "python", "resume-builder", "cv", "freelance",
            "career", "ats", "markdown-resume",
        ],
        "release_tag": "v2.1.0",
        "release_title": "v2.1.0 — Zero-Dependency CLI & Browser ATS Scanner + Printable A4 PDF Invoice Maker",
        "release_notes": (
            f"Run in your browser (100% private, zero uploads, zero sign-up): {BASE_WEB}/career-engine/\n\n"
            "- **Free $0 Starter Resume & Invoice Kit:** https://payhip.com/b/6E3dC\n"
            "- **Complete 12-Template Executive ATS CV, Contract & CRM Master Bundle ($7 one-time):** https://payhip.com/b/NSgyG"
        ),
        "files": {
            "README.md": f"""# 📈 Privacy-First Full-Text ATS Resume Scanner & Free A4 PDF Invoice Generator

[![License: MIT](https://img.shields.io/badge/License-MIT-emerald.svg)](LICENSE)
[![Live Browser App](https://img.shields.io/badge/Open_Free_App-ATS_Scanner_%26_PDF_Invoice-14b8a6)]({BASE_WEB}/career-engine/)
[![Free Starter Kit](https://img.shields.io/badge/Starter_Kit-%240_Free_Download-f59e0b)](https://payhip.com/b/6E3dC)

Most ATS resume checkers force account creation, upload your private CV to remote servers, and charge **$29–$49/month** after two scans.

**CareerPulse Engine** runs **100% locally in your browser or terminal** (English & RTL Arabic), scans 100% of long job postings for exact word-boundary & compound skills (`Process Optimization`, `Power BI`, `CI/CD`, `Project Management`, `SQL`), and includes a **Watermark-Free A4 PDF Freelancer Invoice Maker**.

👉 **[Open Free Live ATS Resume Scanner & PDF Invoice Generator]({BASE_WEB}/career-engine/)**

---

## Run Locally via Python CLI (Zero Dependencies)
```bash
python ats_keyword_scanner.py job_posting.txt my_resume.txt
```
Or inspect our clean single-column starter template in [`templates/single_column_ats_resume.md`](templates/single_column_ats_resume.md).

## 📚 Free Career & Freelancer Guides
- [Why 75% of Resumes Fail ATS Filters (Compound Keywords & Clean Single-Column Parsing)]({BASE_WEB}/guides/how-to-pass-ats-resume-filters-compound-keywords.html)
- [How to Create Clean Watermark-Free A4 PDF Freelancer Invoices (Zero Sign-Up)]({BASE_WEB}/guides/free-printable-a4-pdf-freelancer-invoice-no-signup.html)
- [دليل السيرة الذاتية المتوافقة مع ATS للوظائف العالمية والعمل عن بُعد (Arabic & English)]({BASE_WEB}/guides/arabic-english-bilingual-ats-cv-guide-mena-remote.html)

---

## 🎁 Free Starter Kit ($0) & Complete 12-Template Master Bundle ($7 One-Time)
- 🎁 **[Download Free ATS Resume & PDF Invoice Starter Sample ($0.00)](https://payhip.com/b/6E3dC)**
- 🔥 **[Unlock All 12 Editable ATS Resumes (Tech, Ops, Entry-Level, RTL Arabic), Client Proposal, Anti-Scope-Creep Contract, CRM Tracker & 25 Prompts — $7 One-Time](https://payhip.com/b/NSgyG)**
""",
            "ats_keyword_scanner.py": """#!/usr/bin/env python3
\"\"\"Zero-dependency Compound-Keyword & Word-Boundary ATS Resume Scanner CLI.\"\"\"
import re
import sys

SKILLS = [
    "Python", "SQL", "TypeScript", "React", "Node.js", "AWS", "Docker", "CI/CD",
    "Power BI", "Excel", "Data Analysis", "Project Management", "Process Optimization",
    "Stakeholder Communication", "KPI", "CRM", "REST API", "Agile", "Automation", "AI",
]


def has_skill(text, skill):
    pattern = r"(?<![A-Za-z0-9])" + re.escape(skill.lower()) + r"(?![A-Za-z0-9])"
    return bool(re.search(pattern, text.lower()))


def scan(jd_text, cv_text):
    required = [s for s in SKILLS if has_skill(jd_text, s)]
    if not required:
        print("No tracked technical/compound keywords detected in job description.")
        return
    matched = [s for s in required if has_skill(cv_text, s)]
    missing = [s for s in required if s not in matched]
    pct = int(round((len(matched) / len(required)) * 100))
    print(f"ATS Match Score: {pct}% ({len(matched)}/{len(required)} required skills found)")
    print("Matched :", ", ".join(matched) or "None")
    print("Missing :", ", ".join(missing) or "None — Ready to submit!")


if __name__ == "__main__":
    if len(sys.argv) == 3:
        jd = open(sys.argv[1], encoding="utf-8").read()
        cv = open(sys.argv[2], encoding="utf-8").read()
    else:
        jd = "Hiring Data & Operations Analyst skilled in Python, SQL, Power BI, Project Management, KPI, and Process Optimization."
        cv = "Operations Analyst experienced in Python, Excel, and Stakeholder Communication."
        print("Running built-in demo (pass <job.txt> <cv.txt> to scan custom files):\\n")
    scan(jd, cv)
""",
            "templates/single_column_ats_resume.md": (
                "# FIRSTNAME LASTNAME\n"
                "Target Role Title | City, Country (or Remote) | email@example.com | linkedin.com/in/handle\n\n"
                "## SUMMARY\n"
                "Detail-oriented professional with 4+ years of experience in Project Management, Data Analysis, and Process Optimization.\n\n"
                "## CORE SKILLS\n"
                "Python, SQL, Power BI, Excel Automation, Key Performance Indicators (KPIs), Customer Relationship Management (CRM), Agile Workflows\n\n"
                "## EXPERIENCE\n"
                "**Company Name — Role Title** (2023 – Present)\n"
                "- Automated weekly KPI reporting using Python and SQL, cutting manual preparation time by 45%.\n"
            ),
        },
    }

    repo4 = {
        "name": "whatsapp-booking-qr-menu-landing-page",
        "description": "0.3s Bilingual (Arabic RTL + English LTR) Mobile WhatsApp Appointment Booking & Zero-Commission QR Menu HTML Starter ($0/month static hosting).",
        "homepage": f"{BASE_WEB}/b2b-studio/",
        "topics": [
            "whatsapp-booking", "qr-menu", "landing-page", "landing-page-template",
            "arabic-rtl", "clinic-management", "restaurant-menu", "whatsapp-api",
            "small-business", "html-template", "bilingual", "appointment-booking",
            "dentist-website", "digital-menu", "rtl", "html5", "lead-generation",
            "micro-saas", "egypt", "mena",
        ],
        "release_tag": "v2.1.0",
        "release_title": "v2.1.0 — Bilingual RTL/LTR Mobile WhatsApp Booking & QR Menu Starter",
        "release_notes": (
            f"Customize & preview your live mobile WhatsApp booking page in 10 seconds: {BASE_WEB}/b2b-studio/\n\n"
            "Want all **5 industry HTML templates (Dental/Medical Clinic, Restaurant QR Menu, Real Estate, Retail Shop, Legal/Consulting) + Printable QR Stand Studio + 24h Done-For-You Cloud Setup**? "
            "Get the complete kit ($20 one-time, $0/month forever): https://payhip.com/b/oNG7X"
        ),
        "files": {
            "README.md": f"""# ⚡ Bilingual (Arabic RTL + English) Mobile WhatsApp Booking & QR Menu Starter

[![License: MIT](https://img.shields.io/badge/License-MIT-emerald.svg)](LICENSE)
[![Live Mobile Builder](https://img.shields.io/badge/Live_Previewer-Customize_In_10_Seconds-0284c7)]({BASE_WEB}/b2b-studio/)

81% of mobile visitors abandon slow multi-page business websites before booking. This open-core static HTML starter loads in **0.3 seconds**, requires **$0/month hosting forever** (GitHub Pages / Cloudflare Pages), and opens a **1-tap pre-filled WhatsApp booking message** with a printable reception/table QR code.

👉 **[Test & Customize Live in Your Browser (SpeedLead B2B Studio)]({BASE_WEB}/b2b-studio/)**
📚 **[Read Guide: صفحه حجز واتساب ومنيو QR للعيادات والمطاعم بدون اشتراك شهري]({BASE_WEB}/guides/whatsapp-booking-landing-page-clinics-restaurants-qr.html)**

---

## Quick Start
1. Open `index.html` and replace `201000000000` with your clinic, restaurant, or shop WhatsApp number.
2. Run `python generate_whatsapp_qr.py 201000000000 "https://yourdomain.com"` to generate deep links and QR image URLs.
3. Host free forever on GitHub Pages!

---

## 🚀 Want All 5 Industry Templates + QR Poster Print Studio + Done-For-You 24h Setup?
Upgrade to **SpeedLead B2B Complete Kit ($20 One-Time — Zero Monthly Fees Forever)**:
- **5 Complete Bilingual RTL/LTR HTML Templates:** Medical/Dental Clinic, Zero-Commission Restaurant/Cafe QR Menu, Real Estate Brokerage, Local Brand Quick-Order Shop, and Law/Consulting Office.
- **Printable Reception & Table QR Stand Generator**.
- **24-Hour Done-For-You Cloud Deployment Voucher included**.

👉 **[Live Interactive Mobile Demo]({BASE_WEB}/b2b-studio/)** | ⚡ **[Instant Download & 24h Setup ($20 via Payhip)](https://payhip.com/b/oNG7X)**
""",
            "index.html": """<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
<meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>صفحة الحجز السريع عبر واتساب — SpeedLead Open-Core Starter</title>
<style>
  body { font-family:'Segoe UI',Tahoma,sans-serif; background:#0f172a; margin:0; padding:18px; }
  .card { max-width:480px; margin:20px auto; background:#fff; border-radius:20px; overflow:hidden; box-shadow:0 20px 45px rgba(0,0,0,0.4); }
  .hero { background:linear-gradient(135deg,#0284c7,#0f172a); color:#fff; padding:24px 20px; }
  .body { padding:20px; color:#0f172a; }
  input, select { width:100%; box-sizing:border-box; padding:11px; margin-bottom:10px; border:1px solid #cbd5e1; border-radius:10px; font-size:0.95rem; }
  button { width:100%; background:#16a34a; color:#fff; border:none; padding:14px; border-radius:12px; font-size:1rem; font-weight:800; cursor:pointer; }
</style>
</head>
<body>
  <div class="card">
    <div class="hero">
      <h1 style="margin:0 0 6px;font-size:1.4rem;">عيادة النور التخصصية • حجز فوري</h1>
      <p style="margin:0;opacity:0.9;font-size:0.9rem;">احجز موعدك في ثوانٍ مباشرة عبر واتساب بدون انتظار</p>
    </div>
    <div class="body">
      <select id="srv">
        <option>كشف واستشارة أولية</option>
        <option>حجز موعد في نفس اليوم</option>
        <option>استفسار عن الأسعار والمواعيد</option>
      </select>
      <input id="nm" placeholder="الاسم الكريم">
      <input id="tm" placeholder="الموعد المفضل (مثال: اليوم 6 مساءً)">
      <button onclick="book()">💬 إرسال الحجز عبر واتساب الآن</button>
    </div>
  </div>
<script>
function book() {
  const WA = "201000000000"; // استبدل برقم واتساب النشاط التجاري
  const s = document.getElementById('srv').value;
  const n = document.getElementById('nm').value || 'عميل عبر الصفحة السريعة';
  const t = document.getElementById('tm').value || 'أقرب موعد متاح';
  const msg = encodeURIComponent(`مرحباً، أرغب في حجز: ${s}\\nالاسم: ${n}\\nالموعد: ${t}`);
  window.open(`https://wa.me/${WA}?text=${msg}`, '_blank');
}
</script>
</body>
</html>
""",
            "generate_whatsapp_qr.py": """#!/usr/bin/env python3
\"\"\"Generate pre-filled WhatsApp booking link & printable QR endpoint.\"\"\"
import sys
import urllib.parse


def build_links(phone_digits, landing_url, greeting="مرحباً، أرغب في حجز موعد"):
    wa_url = f"https://wa.me/{phone_digits}?text={urllib.parse.quote(greeting)}"
    qr_img = f"https://api.qrserver.com/v1/create-qr-code/?size=300x300&data={urllib.parse.quote(landing_url)}"
    print("Direct WhatsApp Booking Link:", wa_url)
    print("Printable 300x300 QR PNG URL:", qr_img)


if __name__ == "__main__":
    ph = sys.argv[1] if len(sys.argv) > 1 else "201000000000"
    url = sys.argv[2] if len(sys.argv) > 2 else "https://loomcraft7575-debug.github.io/3-auto-projects/b2b-studio/"
    build_links(ph, url)
""",
        },
    }

    return [repo1, repo2, repo3, repo4]


def main():
    token = get_token()
    state = read_json(STATE_PATH, {"cycles": 0, "public_gists": {}, "indexnow": {}})

    specs = get_discovery_repo_specs()
    # Deploy & sync external repos + gists whenever an owner OAuth/PAT token is available
    # (In GitHub Actions, GITHUB_TOKEN is scoped to MAIN_REPO, so external repo writes are skipped gracefully)
    is_actions_scoped_token = os.environ.get("GITHUB_ACTIONS") == "true" and not os.environ.get("GH_PAT")

    if token and not is_actions_scoped_token:
        for sp in specs:
            deploy_discovery_repo(sp, token)
        configure_main_repo_metadata(token)
        gists = sync_public_discovery_gists(token, state)
    else:
        gists = list((state.get("public_gists") or {}).values())

    all_monitored = [MAIN_REPO] + [s["name"] for s in specs]
    traffic = collect_live_github_traffic(all_monitored, token)

    state["cycles"] = int(state.get("cycles", 0)) + 1
    state["last_sync_utc"] = utc_now()
    state["github_traffic"] = traffic
    write_json(STATE_PATH, state)

    evidence_payload = {
        "agent": "agent-04-traffic-growth",
        "verified_utc": utc_now(),
        "github_traffic": traffic,
        "public_gists_count": len(gists),
        "public_gists": gists,
    }
    write_json(EVIDENCE_PATH, evidence_payload)
    print(
        f"AGENT04_DISCOVERY_ECOSYSTEM_LIVE | Repos={traffic['totals']['repos_monitored']} | "
        f"Gists={len(gists)} | Views14d={traffic['totals']['views_14d']} | Clones14d={traffic['totals']['clones_14d']}"
    )
    return evidence_payload


if __name__ == "__main__":
    main()
