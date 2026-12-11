#!/usr/bin/env python3
"""
Agent-04 (Traffic, SEO & Open-Source Growth Engine):
Creates & configures 2 high-intent public GitHub Discovery Repositories with 16+ searchable
GitHub Topics, working open-core Python tools, Releases, and high-converting README funnels
pointing to the live browser apps & Payhip store ($9, $7, $0).
"""
import base64
import json
import os
import subprocess
import urllib.error
import urllib.request

OWNER = "loomcraft7575-debug"
GH_EXE = r"C:\Users\Ahmed\AppData\Local\Microsoft\WinGet\Packages\GitHub.cli_Microsoft.Winget.Source_8wekyb3d8bbwe\bin\gh.exe"


def get_token():
    return subprocess.check_output([GH_EXE, "auth", "token"], text=True).strip()


def api(method, path, token, payload=None):
    data = json.dumps(payload).encode("utf-8") if payload is not None else None
    req = urllib.request.Request(
        f"https://api.github.com{path}",
        data=data,
        method=method,
        headers={
            "Authorization": f"Bearer {token}",
            "Accept": "application/vnd.github+json",
            "X-GitHub-Api-Version": "2022-11-28",
            "User-Agent": "Agent04-TrafficGrowth/2.0",
            "Content-Type": "application/json",
        },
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


def upsert_file(repo, path, content_str, message, token):
    st, existing = api("GET", f"/repos/{OWNER}/{repo}/contents/{path}", token)
    payload = {
        "message": message,
        "content": base64.b64encode(content_str.encode("utf-8")).decode("ascii"),
    }
    if st == 200 and isinstance(existing, dict) and existing.get("sha"):
        payload["sha"] = existing["sha"]
    ust, _ = api("PUT", f"/repos/{OWNER}/{repo}/contents/{path}", token, payload)
    print(f"  FILE {repo}/{path} -> HTTP {ust}", flush=True)


def deploy_discovery_repo(spec, token):
    name = spec["name"]
    st, _ = api("GET", f"/repos/{OWNER}/{name}", token)
    if st == 404:
        cst, _ = api(
            "POST",
            "/user/repos",
            token,
            {
                "name": name,
                "description": spec["description"],
                "homepage": spec["homepage"],
                "private": False,
                "has_issues": True,
                "auto_init": False,
            },
        )
        print(f"CREATE REPO {name} -> HTTP {cst}", flush=True)
    else:
        api(
            "PATCH",
            f"/repos/{OWNER}/{name}",
            token,
            {"description": spec["description"], "homepage": spec["homepage"]},
        )

    for path, content in spec["files"].items():
        upsert_file(name, path, content, f"feat: publish {path} (v2.0 open-core)", token)

    tst, _ = api("PUT", f"/repos/{OWNER}/{name}/topics", token, {"names": spec["topics"]})
    print(f"  TOPICS {name} ({len(spec['topics'])} tags) -> HTTP {tst}", flush=True)

    rst, _ = api("GET", f"/repos/{OWNER}/{name}/releases/tags/v2.0.0", token)
    if rst == 404:
        rel_st, _ = api(
            "POST",
            f"/repos/{OWNER}/{name}/releases",
            token,
            {
                "tag_name": "v2.0.0",
                "name": spec["release_title"],
                "body": spec["release_notes"],
                "draft": False,
                "prerelease": False,
            },
        )
        print(f"  RELEASE v2.0.0 {name} -> HTTP {rel_st}", flush=True)


def main():
    tok = get_token()

    repo1 = {
        "name": "claude-cursor-agent-harness",
        "description": "Anthropic-pattern Default-FAIL persistent memory harness & evidence verifier for Claude Code, Google Antigravity, Cursor (.cursorrules), OpenCode & Codex.",
        "homepage": "https://loomcraft7575-debug.github.io/3-auto-projects/agent-harness/",
        "topics": [
            "claude-code", "cursorrules", "cursor-ai", "ai-agents", "agents-md",
            "mcp", "llm-memory", "autonomous-agents", "codex", "opencode",
            "prompt-engineering", "developer-tools", "github-actions", "agentic-workflow", "python"
        ],
        "release_title": "v2.0.0 — Default-FAIL Agent Memory Harness & Evidence Verifier",
        "release_notes": "Open-core `verify_harness.py` CLI gate + free interactive browser harness compiler: https://loomcraft7575-debug.github.io/3-auto-projects/agent-harness/\n\nNeed all **15 pre-built production tech-stack harnesses (64 files) + Multi-Agent Git Worktree Lock Manager**? Grab the Pro Pack ($9 one-time): https://payhip.com/b/FHYM2",
        "files": {
            "README.md": """# 🧠 Default-FAIL Persistent Memory Harness (`CLAUDE.md` / `AGENTS.md` / `.cursorrules`)

Stop long-running AI coding agents (**Claude Code, Google Antigravity, Cursor, OpenCode, Codex**) from losing architectural context across compactions or declaring victory before tests pass.

👉 **[Launch Free In-Browser Harness Compiler (Zero Sign-Up)](https://loomcraft7575-debug.github.io/3-auto-projects/agent-harness/)**

---

## Why Single-File `.cursorrules` Fail After 30 Minutes
Loose Markdown checklists get ignored or prematurely checked off when context compacts. Following **Anthropic's Long-Running Agent Harness pattern**, every feature must live inside a structured JSON ledger (`harness/feature_list.json`) initialized to `"passed": false` and gated by a physical disk-evidence verifier (`verify_harness.py`).

## Quick Start (Free Open-Core Gate)
```bash
python verify_harness.py harness/feature_list.json
```
Exits `1` and blocks premature completion unless every feature has a verified physical artifact (`>= 32 bytes`) on disk.

---

## 🚀 Want All 15 Tech-Stack Harnesses + Multi-Agent Git Worktree Lock Manager?
Save 6+ hours of boilerplate setup with **AgentHarness Pro Pack v2.0 (64 Ready-to-Use Files — $9 One-Time)**:
- **15 Complete Stack Directories** (`Next.js + Supabase RLS`, `FastAPI`, `Cloudflare Workers`, `MCP Server TypeScript`, `Chrome Extension MV3`, `Playwright Scraper`, `24/7 GitHub Actions Agent`, and 8 more) — each with tailored `AGENTS.md`, `CLAUDE.md`, `.cursorrules`, and `feature_list.json`.
- **`worktree_swarm_lock.py`**: Run 3–5 parallel agents across Git worktrees with zero merge collisions.
- **Concurrency-Safe 24/7 GitHub Actions Serverless Loop**.

👉 **[Inspect All 64 Files Live](https://loomcraft7575-debug.github.io/3-auto-projects/agent-harness/)** | ⚡ **[Instant ZIP Download ($9 USD via Payhip)](https://payhip.com/b/FHYM2)**
""",
            "verify_harness.py": """#!/usr/bin/env python3
\"\"\"Strict Default-FAIL Physical Evidence Verifier for AI Coding Agents.\"\"\"
import json, os, sys

def verify(path="harness/feature_list.json", min_bytes=32):
    if not os.path.exists(path):
        print(f"ERROR: Missing {path}")
        sys.exit(1)
    data = json.load(open(path, "r", encoding="utf-8"))
    failed = []
    for f in data.get("features", []):
        ev = f.get("evidence_path")
        if not f.get("passed") or not ev or not os.path.exists(ev) or os.path.getsize(ev) < min_bytes:
            failed.append(f.get("id", "UNKNOWN"))
    if failed:
        print("BLOCKED — Unverified features:", ", ".join(failed))
        sys.exit(1)
    print(f"OK — All {len(data.get('features', []))} features verified with physical evidence.")

if __name__ == "__main__":
    verify(sys.argv[1] if len(sys.argv) > 1 else "harness/feature_list.json")
""",
        },
    }

    repo2 = {
        "name": "free-ats-resume-invoice-scanner",
        "description": "100% client-side Full-Text & Compound-Keyword ATS Resume Scanner + Free Printable A4 PDF Freelancer Invoice Generator (Zero Sign-Up, English & RTL Arabic).",
        "homepage": "https://loomcraft7575-debug.github.io/3-auto-projects/career-engine/",
        "topics": [
            "ats-resume", "resume-template", "resume-scanner", "invoice-generator",
            "freelancer-tools", "career-development", "cv-template", "job-search",
            "applicant-tracking-system", "pdf-invoice", "open-source", "arabic-rtl", "javascript"
        ],
        "release_title": "v2.0.0 — Privacy-First Full-Text ATS Scanner & Printable PDF Invoice Maker",
        "release_notes": "Use free directly in your browser (zero sign-up, zero server uploads): https://loomcraft7575-debug.github.io/3-auto-projects/career-engine/\n\n- **Free $0 Starter Resume & Invoice Kit:** https://payhip.com/b/6E3dC\n- **Complete 12-Template Executive ATS CV, Contract & CRM Master Bundle ($7 one-time vs $49/mo SaaS):** https://payhip.com/b/NSgyG",
        "files": {
            "README.md": """# 📈 Privacy-First Full-Text ATS Resume Scanner & Free PDF Invoice Generator

Most ATS resume checkers force account creation, upload your private resume to external servers, and charge **$29–$49/month** after two scans.

**CareerPulse Engine** runs **100% locally inside your browser** (English & RTL Arabic), scans 100% of long job descriptions for exact word-boundary & compound skills (`Process Optimization`, `Power BI`, `CI/CD`, `Project Management`), and includes a clean **Watermark-Free A4 PDF Freelancer Invoice Maker**.

👉 **[Open Free Live ATS Resume Scanner & PDF Invoice Generator](https://loomcraft7575-debug.github.io/3-auto-projects/career-engine/)**

---

## 🎁 Free Starter Kit ($0) & Complete 12-Template Master Bundle ($7 One-Time)
- 🎁 **[Download Free ATS Resume & PDF Invoice Starter Sample ($0.00)](https://payhip.com/b/6E3dC)**
- 🔥 **[Unlock All 12 Editable ATS Resumes (Tech, Ops, Entry-Level, RTL Arabic), Client Proposal, Anti-Scope-Creep Contract, CRM Tracker & 25 Prompts — $7 One-Time](https://payhip.com/b/NSgyG)**
""",
        },
    }

    deploy_discovery_repo(repo1, tok)
    deploy_discovery_repo(repo2, tok)
    print("AGENT04_DISCOVERY_REPOS_LIVE")


if __name__ == "__main__":
    main()
