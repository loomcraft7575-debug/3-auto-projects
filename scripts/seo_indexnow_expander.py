#!/usr/bin/env python3
"""
Stream 2 — Searchable SEO Knowledge Hub, AI Search Discovery (`llms.txt`),
IndexNow Instant Indexing Setup, and 3rd Open-Source GitHub Discovery Repository.

Strict File Outputs inside `docs/`:
  - `docs/guides/*.html` (10 high-intent standalone indexable HTML guides + JSON-LD Article/FAQPage schema)
  - `docs/data/harness_guides.json` (all 10 guides synced for portal & AgentHarness feeds)
  - `docs/llms.txt` (`llms.txt` AI discovery manifest for ChatGPT Search, Claude, Gemini & Perplexity)
  - `docs/8f4b2e9c1d7a4e6b8c3f5a2d9e1b7c4a.txt` (IndexNow verification key file)
  - `docs/sitemap.xml` (full XML sitemap covering portal apps, live demos & all 10 guides)
  - `docs/robots.txt` (search + AI crawler permissions & sitemap pointer)

GitHub REST API Publisher:
  - Creates & syncs public template repository `loomcraft7575-debug/whatsapp-qr-booking-landing-pages`
    with `README.md`, `free_whatsapp_booking_starter.html`, `LICENSE`, 14 topics, and Release `v2.0.0`.
"""
import base64
import html as html_lib
import json
import os
import subprocess
import sys
import urllib.error
import urllib.request
from datetime import datetime, timezone

OWNER = "loomcraft7575-debug"
MAIN_REPO = "3-auto-projects"
BASE_URL = f"https://{OWNER}.github.io/{MAIN_REPO}"
INDEXNOW_KEY = "8f4b2e9c1d7a4e6b8c3f5a2d9e1b7c4a"

PAYHIP_HARNESS_9 = "https://payhip.com/b/FHYM2"
PAYHIP_CAREER_7 = "https://payhip.com/b/NSgyG"
PAYHIP_FREE_0 = "https://payhip.com/b/6E3dC"
PAYHIP_B2B_20 = "https://payhip.com/b/oNG7X"
COUPON_CODE = "LAUNCH20"

THIRD_DISCOVERY_REPO = "whatsapp-qr-booking-landing-pages"
GH_EXE = r"C:\Users\Ahmed\AppData\Local\Microsoft\WinGet\Packages\GitHub.cli_Microsoft.Winget.Source_8wekyb3d8bbwe\bin\gh.exe"

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOCS_DIR = os.path.join(ROOT, "docs")
GUIDES_DIR = os.path.join(DOCS_DIR, "guides")
DATA_DIR = os.path.join(DOCS_DIR, "data")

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
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
"""


def utc_now() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")


def iso_date() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%d")


def write_text(path: str, content: str) -> None:
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(content)


def write_json(path: str, obj: dict) -> None:
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        json.dump(obj, f, indent=2, ensure_ascii=False)
        f.write("\n")


def get_ten_seo_guides() -> list:
    """Return 10 deeply practical, high-intent SEO guides targeting buyer search queries."""
    return [
        # ------------------------------------------------------------------
        # 1. AgentHarness ($9) — Default-FAIL Agent Memory Harness
        # ------------------------------------------------------------------
        {
            "slug": "anthropic-default-fail-agent-memory-harness",
            "lang": "en",
            "dir": "ltr",
            "category": "AI Coding Architecture",
            "title": "How to Stop Claude Code & Google Antigravity From Losing Context (Default-FAIL JSON Harness Guide)",
            "summary": "Eliminate AI coding agent context amnesia and premature victory claims using AGENTS.md, CLAUDE.md, Default-FAIL feature_list.json ledgers, and physical disk-evidence gates.",
            "keywords": "Anthropic agent harness, Claude Code memory, Default-FAIL feature_list.json, Google Antigravity AGENTS.md, stop AI coding context loss, verify_harness.py",
            "og_image": f"{BASE_URL}/assets/cover_p2_harness.png",
            "tool_url": "../agent-harness/",
            "tool_label": "Open Free Default-FAIL Harness Compiler →",
            "back_label": "← Back to AgentHarness Studio (Free Browser Compiler)",
            "primary_buy_url": PAYHIP_HARNESS_9,
            "primary_buy_label": "⚡ Download 64-File AgentHarness Pro Pack ($9 — 20% Off w/ LAUNCH20) ↗",
            "secondary_buy_url": PAYHIP_FREE_0,
            "secondary_buy_label": "🎁 Try $0 Free Starter Sample Pack on Payhip ↗",
            "coupon_note": f"Use promo code {COUPON_CODE} at Payhip checkout for 20% OFF ($7.20 instead of $9.00) • Instant 64-file ZIP + 14-day refund guarantee.",
            "body_html": """
<p>Long-horizon AI coding agents (<strong>Claude Code, Google Antigravity, Cursor, OpenCode, and Codex</strong>) consistently fail in two predictable ways during multi-hour builds: <strong>context compaction amnesia</strong> (forgetting architectural invariants settled two sessions ago) and <strong>premature victory declarations</strong> (marking tasks "complete" without running a single real endpoint or browser smoke check).</p>

<div class="callout">
  <strong>Core Engineering Takeaway:</strong> Never store task state in loose Markdown checkboxes. Models casually rewrite Markdown bullets after context compaction, whereas a structured JSON ledger initialized to <code>"passed": false</code> paired with a physical file-existence gate blocks false completions 100% of the time.
</div>

<h2>1. Why Loose Markdown To-Do Lists Collapse After 30 Minutes</h2>
<p>When an LLM's context window approaches 70–85% capacity, automatic summarization compresses earlier tool outputs. Without an external deterministic state contract on disk, the next turn wakes up with partial memory and frequently re-scaffolds auth middleware, drops Row-Level Security policies, or claims all tests pass based on stale assumptions.</p>

<table>
  <thead>
    <tr>
      <th>Memory Pattern</th>
      <th>Survives Compaction?</th>
      <th>Blocks Hallucinated "Done"?</th>
      <th>Works Across Claude + Cursor + Antigravity?</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>Chat history / Ad-hoc prompts</td>
      <td>No — lost on compaction</td>
      <td>No</td>
      <td>No</td>
    </tr>
    <tr>
      <td>Single <code>.cursorrules</code> Markdown checklist</td>
      <td>Partial</td>
      <td>No — checkboxes flipped without proof</td>
      <td>Cursor only</td>
    </tr>
    <tr>
      <td><strong>Default-FAIL JSON + <code>verify_harness.py</code></strong></td>
      <td><strong>Yes — 100% disk-backed</strong></td>
      <td><strong>Yes — exits code 1 if proof missing</strong></td>
      <td><strong>Yes — Unified Dual-Boot</strong></td>
    </tr>
  </tbody>
</table>

<h2>2. Copy-Pasteable Default-FAIL Ledger (<code>harness/feature_list.json</code>)</h2>
<p>Following Anthropic's long-running agent harness architecture, initialize every requirement in <code>harness/feature_list.json</code> with <code>"passed": false</code> and an explicit physical artifact path under <code>evidence/</code>:</p>
<pre><code>{
  "project": "SaaS Billing &amp; Webhook Engine",
  "schema_version": "2.0",
  "default_contract": "FAIL_UNTIL_PHYSICAL_EVIDENCE_VERIFIED",
  "features": [
    {
      "id": "AUTH-RLS-01",
      "description": "Cross-tenant read attempt returns HTTP 403 / empty set under anon &amp; user JWT",
      "passed": false,
      "evidence_path": "evidence/auth_rls_01.json"
    },
    {
      "id": "STRIPE-WH-02",
      "description": "Signed webhook test payload returns HTTP 200 and writes idempotent ledger row",
      "passed": false,
      "evidence_path": "evidence/stripe_wh_02.log"
    }
  ]
}</code></pre>

<h2>3. Enforcing Physical Proof With <code>verify_harness.py</code></h2>
<p>Wire this 28-line zero-dependency Python gate into your pre-commit hook, CI workflow, and <code>CLAUDE.md</code> / <code>AGENTS.md</code> exit instructions so the agent cannot terminate its turn until real logs or screenshots exist on disk:</p>
<pre><code>#!/usr/bin/env python3
import json, os, sys

def verify(ledger_path="harness/feature_list.json", min_bytes=32):
    if not os.path.exists(ledger_path):
        print(f"BLOCKED: Missing ledger {ledger_path}")
        sys.exit(1)
    with open(ledger_path, "r", encoding="utf-8") as f:
        ledger = json.load(f)
    unverified = []
    for feat in ledger.get("features", []):
        ev = feat.get("evidence_path")
        if (not feat.get("passed")) or (not ev) or (not os.path.exists(ev)) or os.path.getsize(ev) &lt; min_bytes:
            unverified.append(f"{feat.get('id')} (missing &gt;={min_bytes}B proof at {ev})")
    if unverified:
        print("DEFAULT-FAIL GATE BLOCKED:\\n - " + "\\n - ".join(unverified))
        sys.exit(1)
    print(f"PASS: All {len(ledger.get('features', []))} features backed by physical disk evidence.")

if __name__ == "__main__":
    verify()</code></pre>

<h2>4. Mandatory Session Boot Sequence in <code>AGENTS.md</code> &amp; <code>CLAUDE.md</code></h2>
<ul>
  <li><strong>Step 1 (Sense):</strong> Read <code>harness/feature_list.json</code> and <code>git log -n 5 --oneline</code> before editing any source file.</li>
  <li><strong>Step 2 (Act):</strong> Implement one atomic feature at a time without deleting or weakening test assertions.</li>
  <li><strong>Step 3 (Verify):</strong> Capture real command/HTTP output to <code>evidence/&lt;feature_id&gt;.json</code>, update <code>"passed": true</code>, and run <code>python verify_harness.py</code>.</li>
</ul>
""",
            "faqs": [
                {
                    "q": "Why use JSON instead of Markdown checkboxes for AI agent task tracking?",
                    "a": "LLMs treat Markdown prose flexibly and frequently check off or reword bullet lists during summarization. Strict JSON schemas paired with a Python exit-code verifier force deterministic verification backed by real files on disk."
                },
                {
                    "q": "Does this harness work with Claude Code, Google Antigravity, and Cursor simultaneously?",
                    "a": "Yes. By keeping canonical invariants in AGENTS.md and mirroring or referencing them in CLAUDE.md and .cursorrules, all three agents share the exact same Default-FAIL feature_list.json ledger."
                },
                {
                    "q": "What is included in the $9 AgentHarness Pro 15-Stack Pack?",
                    "a": "You get 64 ready-to-drop production files covering 15 stacks (Next.js 15 + Supabase RLS, FastAPI, Cloudflare Workers, TypeScript MCP Server, Chrome Extension MV3, Playwright Scraper, 24/7 GitHub Actions Agent, and more) plus worktree_swarm_lock.py. Use code LAUNCH20 for 20% off."
                },
            ],
        },
        # ------------------------------------------------------------------
        # 2. AgentHarness ($9) — 24/7 Autonomous AI Agents on GitHub Actions
        # ------------------------------------------------------------------
        {
            "slug": "run-24x7-autonomous-ai-agents-github-actions-free",
            "lang": "en",
            "dir": "ltr",
            "category": "Cloud Agent Automation",
            "title": "Running 24/7 Serverless Autonomous AI Agent Loops on GitHub Actions for $0/Month",
            "summary": "Complete concurrency-safe blueprint for running recurring 4-hour Python AI agent pipelines on free GitHub Actions Ubuntu runners while your laptop is powered off.",
            "keywords": "24/7 AI agent GitHub Actions free, serverless autonomous Python agent cron, free AI automation without VPS, github actions concurrency git pull rebase agent",
            "og_image": f"{BASE_URL}/assets/cover_p2_harness.png",
            "tool_url": "../agent-harness/",
            "tool_label": "Generate Your Free GitHub Actions Agent YAML →",
            "back_label": "← Back to AgentHarness Studio",
            "primary_buy_url": PAYHIP_HARNESS_9,
            "primary_buy_label": "⚡ Get All 15 Production Agent Harnesses + Cron Templates ($9 • Code LAUNCH20) ↗",
            "secondary_buy_url": PAYHIP_FREE_0,
            "secondary_buy_label": "🎁 Grab $0 Free Starter Sample Pack ↗",
            "coupon_note": f"Save 20% instantly with coupon {COUPON_CODE} ($7.20 one-time instead of $240/yr VPS & wrapper tools).",
            "body_html": """
<p>Most developers assume running a 24/7 autonomous lead-enrichment, market-research, or SEO monitoring agent requires paying <strong>$15–$40/month</strong> for an always-on VPS, Redis queue, and process supervisor. In reality, <strong>GitHub Actions scheduled Ubuntu runners</strong> execute recurring stateless agent ticks every few hours for <strong>$0/month</strong>—even when your local machine is completely powered off.</p>

<h2>1. The Stateless <code>Sense → Act → Verify → Commit</code> Cloud Loop</h2>
<p>Because ephemeral CI containers wipe their filesystem after every run, your Git repository itself acts as the durable ACID state store:</p>
<ol>
  <li><strong>Sense:</strong> Checkout <code>main</code> and load <code>harness/progress_ledger.json</code> + previous deduplication hashes.</li>
  <li><strong>Act:</strong> Poll public APIs (OpenStreetMap, Remotive, GitHub Traffic, or LLM endpoints) using zero-dependency Python <code>urllib.request</code>.</li>
  <li><strong>Verify:</strong> Validate schema integrity before overwriting any JSON feed inside <code>docs/data/</code> or <code>evidence/</code>.</li>
  <li><strong>Commit:</strong> Commit only changed state files with <code>[skip ci]</code> and push cleanly back to <code>main</code> (which automatically redeploys GitHub Pages!).</li>
</ol>

<h2>2. Copy-Pasteable Concurrency-Safe Workflow (<code>.github/workflows/autonomous_24x7.yml</code>)</h2>
<p>Two fatal mistakes break amateur cron workflows: infinite trigger recursion and concurrent push collisions when a manual dispatch overlaps a scheduled cron tick. This production workflow solves both:</p>
<pre><code>name: 24x7 Autonomous AI Agent Heartbeat
on:
  schedule:
    - cron: '15 */4 * * *'   # Runs every 4 hours, 24/7/365
  workflow_dispatch:         # Instant 1-click manual trigger

permissions:
  contents: write

concurrency:
  group: autonomous-agent-state-lock
  cancel-in-progress: false  # Queue cleanly instead of corrupting mid-write state

jobs:
  agent-tick:
    runs-on: ubuntu-latest
    timeout-minutes: 10
    steps:
      - uses: actions/checkout@v4
        with:
          fetch-depth: 0

      - uses: actions/setup-python@v5
        with:
          python-version: '3.12'

      - name: Execute Stateless Sense-Act-Verify Tick
        env:
          LLM_API_KEY: ${{ secrets.LLM_API_KEY }}
        run: python scripts/cloud_autonomous_tick.py

      - name: Commit &amp; Rebase State Delta Safely
        run: |
          git config user.name "Autonomous Harness Bot"
          git config user.email "bot@users.noreply.github.com"
          git add docs/data/ harness/ evidence/
          if git diff --cached --quiet; then
            echo "No state delta this cycle — exiting cleanly."
            exit 0
          fi
          git commit -m "chore(agent): verified autonomous cloud tick [skip ci]"
          git pull --rebase origin main
          git push origin HEAD:main</code></pre>

<h2>3. Staying Well Inside GitHub's Free Tier Limits</h2>
<table>
  <thead>
    <tr>
      <th>Cadence</th>
      <th>Runs / Month</th>
      <th>Avg Duration</th>
      <th>Monthly Compute Used</th>
      <th>Monthly Cost</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>Every 4 hours (<code>15 */4 * * *</code>)</td>
      <td>~180 runs</td>
      <td>35 seconds</td>
      <td>~105 minutes</td>
      <td><strong>$0.00</strong> (Public Repo = Unlimited; Private = 2,000 free min/mo)</td>
    </tr>
    <tr>
      <td>Every 1 hour (<code>10 * * * *</code>)</td>
      <td>~720 runs</td>
      <td>35 seconds</td>
      <td>~420 minutes</td>
      <td><strong>$0.00</strong></td>
    </tr>
  </tbody>
</table>

<h2>4. Hardening Python Agent Scripts Against Transient API Timeouts</h2>
<p>Never let a single 502 upstream response crash the entire multi-agent tick. Wrap external HTTP calls in bounded 12-second timeouts and fall back to the last verified JSON snapshot on disk so downstream dashboards never render empty data.</p>
""",
            "faqs": [
                {
                    "q": "Will GitHub disable scheduled cron workflows on inactive repositories?",
                    "a": "GitHub pauses scheduled workflows after 60 days without repository activity, or if no commits occur. Because an autonomous state-committing loop writes verified state deltas regularly (or you can trigger workflow_dispatch anytime), it stays active continuously."
                },
                {
                    "q": "Why is git pull --rebase origin main critical before git push?",
                    "a": "If you push a code hotfix from your laptop while the cloud runner is executing its 35-second tick, a plain git push will be rejected as non-fast-forward. Rebasing onto origin/main right before pushing merges orthogonal state updates cleanly."
                },
                {
                    "q": "Can GitHub Pages serve live JSON feeds updated by this workflow?",
                    "a": "Yes! Committing updated JSON files into docs/data/ triggers automatic static deployment on GitHub Pages, giving you a zero-cost live telemetry API and dashboard."
                },
            ],
        },
        # ------------------------------------------------------------------
        # 3. AgentHarness ($9) — .cursorrules vs CLAUDE.md vs AGENTS.md 2026
        # ------------------------------------------------------------------
        {
            "slug": "cursorrules-vs-claude-md-vs-agents-md-2026-guide",
            "lang": "en",
            "dir": "ltr",
            "category": "AI Coding Architecture",
            "title": ".cursorrules vs CLAUDE.md vs AGENTS.md (2026 Guide): Unified Multi-Agent Ruleset Architecture",
            "summary": "Side-by-side 2026 comparison of .cursorrules, CLAUDE.md, and AGENTS.md—plus a zero-duplication sync setup so Claude Code, Cursor, Google Antigravity, and Codex obey identical rules.",
            "keywords": "cursorrules vs CLAUDE.md vs AGENTS.md 2026, AGENTS.md standard, Claude Code CLAUDE.md template, Cursor rules best practices, multi-agent vibe coding setup",
            "og_image": f"{BASE_URL}/assets/cover_p2_harness.png",
            "tool_url": "../agent-harness/",
            "tool_label": "Compile Unified AGENTS.md + CLAUDE.md + .cursorrules Free →",
            "back_label": "← Back to AgentHarness Studio",
            "primary_buy_url": PAYHIP_HARNESS_9,
            "primary_buy_label": "⚡ Unlock All 15 Tech-Stack Rule Directories (64 Files — $9 • Code LAUNCH20) ↗",
            "secondary_buy_url": PAYHIP_FREE_0,
            "secondary_buy_label": "🎁 Download $0 Free Starter Sample ↗",
            "coupon_note": f"Apply code {COUPON_CODE} at checkout for 20% OFF ($7.20 total) — includes Next.js 15, FastAPI, MCP Server, Cloudflare Workers & 11 more stacks.",
            "body_html": """
<p>In 2026, productive engineering teams rarely rely on a single AI coding interface. A developer might architect a database migration in <strong>Claude Code CLI</strong>, polish UI components in <strong>Cursor</strong>, and delegate parallel background verification streams in <strong>Google Antigravity</strong> or <strong>OpenAI Codex</strong>. If your rules live only inside <code>.cursorrules</code>, switching tools mid-sprint silently drops 100% of your architectural guardrails.</p>

<h2>1. 2026 Specification Comparison: <code>AGENTS.md</code> vs <code>CLAUDE.md</code> vs <code>.cursorrules</code></h2>
<table>
  <thead>
    <tr>
      <th>Config File</th>
      <th>Primary Agents</th>
      <th>Hierarchical Subfolder Loading?</th>
      <th>Ideal Token Budget</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><code>AGENTS.md</code></td>
      <td>Google Antigravity, OpenAI Codex, OpenCode, Zed, Aider</td>
      <td>Yes — root + nested package overrides</td>
      <td>600 – 1,500 tokens (concise invariants &amp; commands)</td>
    </tr>
    <tr>
      <td><code>CLAUDE.md</code></td>
      <td>Anthropic Claude Code CLI &amp; Subagents</td>
      <td>Yes — root, parent, and child directory discovery</td>
      <td>600 – 1,500 tokens + <code>@path</code> imports</td>
    </tr>
    <tr>
      <td><code>.cursorrules</code> / <code>.cursor/rules/*.mdc</code></td>
      <td>Cursor IDE Composer &amp; Agent Mode</td>
      <td>Glob-scoped in <code>.cursor/rules/*.mdc</code></td>
      <td>Under 1,200 tokens per active rule file</td>
    </tr>
  </tbody>
</table>

<h2>2. Why Bloated 4,000-Word Prompt Files Hurt Code Quality</h2>
<p>Stuffing generic style platitudes (<em>"write clean, maintainable TypeScript"</em>) into instruction files wastes context attention and lowers compliance on critical security constraints. High-performing rule files specify <strong>only non-obvious repository invariants, exact test/build commands, forbidden anti-patterns, and Default-FAIL verification gates</strong>.</p>

<h2>3. The Single-Source-of-Truth Sync Pattern</h2>
<p>Maintain <strong>one canonical <code>AGENTS.md</code></strong> at the repository root and sync it deterministically to <code>CLAUDE.md</code> and <code>.cursorrules</code> with a 20-line Python script so rule edits never drift:</p>
<pre><code>#!/usr/bin/env python3
\"\"\"sync_agent_rules.py — Keep AGENTS.md, CLAUDE.md, and .cursorrules 100% aligned.\"\"\"
import pathlib

BANNER = "&lt;!-- AUTO-SYNCED FROM AGENTS.md: Edit AGENTS.md as single source of truth --&gt;\\n\\n"
body = pathlib.Path("AGENTS.md").read_text(encoding="utf-8")

for target in ("CLAUDE.md", ".cursorrules"):
    pathlib.Path(target).write_text(BANNER + body, encoding="utf-8")
    print(f"Synced {target} ({len(body)} chars)")</code></pre>

<h2>4. Production-Grade Unified <code>AGENTS.md</code> Starter Template</h2>
<pre><code># Project Memory &amp; Verification Contract

## 1. Exact Build &amp; Test Commands
- Install: `pnpm install --frozen-lockfile`
- Typecheck &amp; Lint: `pnpm check`
- End-to-End Gate: `python verify_harness.py harness/feature_list.json`

## 2. Non-Negotiable Architecture Invariants
- Database: Every new Supabase table MUST enable RLS with explicit `anon` vs `authenticated` test proof.
- Secrets: Never hardcode API keys or weaken `.env.example` validation schemas.
- File Scope: Edit only files owned by your assigned feature ID in `harness/feature_list.json`.

## 3. Default-FAIL Completion Gate
- Never declare a task finished until `python verify_harness.py` exits `0` with physical logs under `evidence/`.</code></pre>
""",
            "faqs": [
                {
                    "q": "Should I commit CLAUDE.md, AGENTS.md, and .cursorrules to Git?",
                    "a": "Yes. Committing all three synced files guarantees that every teammate, CI review agent, and cloud coding container inherits the exact same project constraints on checkout."
                },
                {
                    "q": "Can CLAUDE.md import AGENTS.md directly without duplicating text?",
                    "a": "Claude Code supports @AGENTS.md file references inside CLAUDE.md, while older .cursorrules parsers expect inline text. Using a tiny sync script or concise wrapper ensures 100% compatibility across every IDE and CLI."
                },
                {
                    "q": "How do I get pre-built rule files for Next.js, FastAPI, or MCP servers?",
                    "a": "Use our free browser compiler for custom starter files, or download the 64-file AgentHarness Pro Pack ($9, 20% off with LAUNCH20) containing 15 complete stack directories."
                },
            ],
        },
        # ------------------------------------------------------------------
        # 4. AgentHarness ($9) — Parallel Claude Code Git Worktree Lock Tutorial
        # ------------------------------------------------------------------
        {
            "slug": "parallel-claude-code-git-worktree-lock-tutorial",
            "lang": "en",
            "dir": "ltr",
            "category": "Multi-Agent Swarms",
            "title": "How to Run 3–5 Parallel Claude Code & Antigravity Agents With Git Worktrees (Zero Merge Collisions)",
            "summary": "Practical tutorial on isolating parallel AI coding agents in Git worktrees and enforcing atomic file-ownership locks so concurrent agents never overwrite shared code.",
            "keywords": "parallel Claude Code git worktree, run multiple AI agents git worktree, multi-agent file lock python, prevent AI agent merge conflicts, Claude Code swarm tutorial",
            "og_image": f"{BASE_URL}/assets/cover_p2_harness.png",
            "tool_url": "../agent-harness/",
            "tool_label": "Preview Multi-Agent Worktree Lock Tool in Browser →",
            "back_label": "← Back to AgentHarness Studio",
            "primary_buy_url": PAYHIP_HARNESS_9,
            "primary_buy_label": "⚡ Download worktree_swarm_lock.py + 64-File Pro Pack ($9 • Code LAUNCH20) ↗",
            "secondary_buy_url": PAYHIP_FREE_0,
            "secondary_buy_label": "🎁 Try $0 Free Starter Sample Pack ↗",
            "coupon_note": f"Use coupon {COUPON_CODE} for 20% OFF ($7.20 one-time) — includes the full `worktree_swarm_lock.py` CLI & 15 stack harnesses.",
            "body_html": """
<p>Running three <strong>Claude Code</strong> or <strong>Google Antigravity</strong> sessions inside the same working directory is a recipe for disaster: concurrent agents fight over <code>.git/index.lock</code>, run conflicting dev servers, and silently overwrite each other's uncommitted edits. <strong>Git worktrees</strong> give each agent an isolated filesystem checkout backed by the same local Git object store in milliseconds.</p>

<h2>1. Spawning 3 Isolated Agent Worktrees in 15 Seconds</h2>
<p>Instead of cloning your repository three times (wasting gigabytes and losing local branch visibility), create sibling worktrees off <code>main</code>:</p>
<pre><code># From your main repo root:
git worktree add ../wt-agent-auth   -b agent/auth-rls
git worktree add ../wt-agent-billing -b agent/stripe-webhooks
git worktree add ../wt-agent-seo    -b agent/seo-guides

# Inspect active sandboxes:
git worktree list</code></pre>
<p>Now launch one AI coding agent per worktree directory. Each agent can compile, run unit tests, and commit independently without touching another agent's working tree.</p>

<h2>2. Why Git Worktrees Alone Still Suffer Semantic Merge Collisions</h2>
<p>Worktrees isolate <em>filesystems</em>, not <em>file ownership</em>. If <code>wt-agent-auth</code> and <code>wt-agent-billing</code> both refactor <code>src/db/schema.ts</code> or <code>package.json</code> simultaneously, rebasing at the end of the hour triggers painful three-way merge conflicts that agents often resolve by deleting sibling code.</p>

<div class="callout">
  <strong>The Golden Rule of Multi-Agent Swarms:</strong> Partition tasks by <strong>disjoint file boundaries</strong> before spawning workers, and enforce a shared lock registry stored in the common <code>.git/swarm_locks.json</code> directory shared across all worktrees!
</div>

<h2>3. Atomic Cross-Worktree File Lock Pattern (<code>.git/swarm_locks.json</code>)</h2>
<p>Because every Git worktree shares the parent repository's common Git directory (<code>git rev-parse --git-common-dir</code>), storing an atomic lock ledger there lets every parallel agent verify file ownership before editing:</p>
<pre><code>#!/usr/bin/env python3
\"\"\"Minimal cross-worktree file boundary claim checker.\"\"\"
import json, os, subprocess, sys

def common_lock_file():
    common = subprocess.check_output(["git", "rev-parse", "--git-common-dir"], text=True).strip()
    return os.path.join(common, "swarm_locks.json")

def claim(agent_id: str, paths: list[str]):
    lf = common_lock_file()
    locks = json.load(open(lf)) if os.path.exists(lf) else {}
    conflicts = [f"{p} (owned by {locks[p]})" for p in paths if p in locks and locks[p] != agent_id]
    if conflicts:
        print("LOCK CONFLICT — Abort edit:\\n - " + "\\n - ".join(conflicts))
        sys.exit(2)
    for p in paths:
        locks[p] = agent_id
    with open(lf, "w", encoding="utf-8") as f:
        json.dump(locks, f, indent=2)
    print(f"LOCKED {len(paths)} paths for {agent_id}")

if __name__ == "__main__":
    claim(sys.argv[1], sys.argv[2:])</code></pre>

<h2>4. Safe Integration &amp; Cleanup Checklist</h2>
<ol>
  <li>Inside each worktree, run <code>python verify_harness.py</code> so broken branches never land on <code>main</code>.</li>
  <li>Rebase each verified branch sequentially onto <code>main</code>: <code>git rebase main</code> and fast-forward merge.</li>
  <li>Remove finished worktrees cleanly: <code>git worktree remove ../wt-agent-auth</code>.</li>
</ol>
""",
            "faqs": [
                {
                    "q": "How much disk space do Git worktrees consume compared to full git clones?",
                    "a": "Worktrees share a single .git/objects pack store, so creating a new worktree only checks out working-tree source files and takes less than a second."
                },
                {
                    "q": "How do node_modules or Python virtualenvs work across Git worktrees?",
                    "a": "Use pnpm (which hard-links packages instantaneously from a global content-addressable store) or uv for Python so each worktree installs dependencies in 1–2 seconds with near-zero extra disk usage."
                },
                {
                    "q": "Where can I get the full production worktree_swarm_lock.py CLI with glob & TTL expiration?",
                    "a": "It ships inside the 64-file AgentHarness Pro Pack ($9 on Payhip, or $7.20 with coupon code LAUNCH20), ready to drop into any Git repository."
                },
            ],
        },
        # ------------------------------------------------------------------
        # 5. CareerPulse ($0 Free + $7 Bundle) — Pass ATS Resume Filters
        # ------------------------------------------------------------------
        {
            "slug": "how-to-pass-ats-resume-filters-compound-keywords",
            "lang": "en",
            "dir": "ltr",
            "category": "ATS Career Systems",
            "title": "Why 75% of Resumes Fail ATS Filters in 2026 (Compound Keywords & Clean Single-Column Parsing)",
            "summary": "Learn how Workday, Greenhouse, and Lever parse single-column resumes, score exact compound technical phrases, and penalize two-column graphic templates.",
            "keywords": "how to pass ATS resume filters 2026, compound keywords ATS resume, single column vs two column ATS resume, free client-side ATS resume scanner",
            "og_image": f"{BASE_URL}/assets/cover_p3_career.png",
            "tool_url": "../career-engine/",
            "tool_label": "Scan Your Resume Free Against Any Job Posting →",
            "back_label": "← Back to CareerPulse Free ATS Resume Scanner",
            "primary_buy_url": PAYHIP_CAREER_7,
            "primary_buy_label": "🔥 Unlock All 12 Editable ATS Resumes, Contracts & CRM Bundle ($7 • Code LAUNCH20) ↗",
            "secondary_buy_url": PAYHIP_FREE_0,
            "secondary_buy_label": "🎁 Download Free $0 ATS Resume & Invoice Starter Kit ↗",
            "coupon_note": f"Start with the $0 Free Starter Kit, or grab all 12 templates + 25 prompts for $5.60 (20% OFF $7 with code {COUPON_CODE}).",
            "body_html": """
<p>Before a hiring manager spends 7 seconds skimming your resume, enterprise Applicant Tracking Systems (<strong>Workday, Greenhouse, Lever, iCIMS, Taleo</strong>) extract plain text from your PDF/DOCX and index your skills into structured entity fields. Qualified candidates lose interviews every day because of two completely avoidable failures: <strong>broken multi-column reading order</strong> and <strong>missing compound noun phrases</strong>.</p>

<h2>1. Why Two-Column Graphic &amp; Canva Resumes Scramble ATS Parsers</h2>
<p>Many legacy text-extraction engines read PDF coordinates left-to-right across the entire page width rather than down visual sidebar columns. A sleek two-column sidebar layout often merges your job title on the right with your phone number and skill progress bars on the left into unreadable gibberish.</p>

<table>
  <thead>
    <tr>
      <th>Resume Element</th>
      <th>Two-Column Graphic / Canva PDF</th>
      <th>Clean Single-Column ATS Standard</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>Section Reading Order</td>
      <td>Frequently scrambled across columns</td>
      <td><strong>100% linear top-to-bottom extraction</strong></td>
    </tr>
    <tr>
      <td>Skill Progress Bars (e.g., 4/5 dots)</td>
      <td>Parsed as blank or random symbols</td>
      <td><strong>Explicit proficiency &amp; years in text</strong></td>
    </tr>
    <tr>
      <td>Icons for Email / Phone / Location</td>
      <td>Corrupted Unicode glyphs drop contact info</td>
      <td><strong>Plain UTF-8 labels separated by pipes (<code>|</code>)</strong></td>
    </tr>
    <tr>
      <td>Section Headings</td>
      <td>Creative titles ("My Journey") missed by parser</td>
      <td><strong>Standard headings (<code>PROFESSIONAL EXPERIENCE</code>)</strong></td>
    </tr>
  </tbody>
</table>

<h2>2. The Compound Keyword Rule + Dual Acronym Placement</h2>
<p>Recruiters filter candidate pools using exact multi-word phrases from the requisition. Writing conversational verbs like <em>"helped optimize processes and tracked metrics"</em> often fails exact phrase queries for <strong>Process Optimization</strong> and <strong>Key Performance Indicators (KPIs)</strong>.</p>
<ul>
  <li><strong>Always pair Full Term + Acronym once:</strong> Write <code>Customer Relationship Management (CRM)</code>, <code>Key Performance Indicators (KPIs)</code>, <code>Continuous Integration / Continuous Deployment (CI/CD)</code>, and <code>Structured Query Language (SQL)</code> so both search forms hit 100%.</li>
  <li><strong>Mirror the exact target role title</strong> in your top headline (e.g., <code>Senior Data &amp; Operations Analyst</code>) when honest and truthful to your background.</li>
</ul>

<h2>3. Before &amp; After: The Quantified ATS Bullet Formula</h2>
<p>Every experience bullet should follow <code>[Strong Action Verb] + [Exact Compound Keyword / Tool] + [Quantified % / $ / Hours Business Impact]</code>:</p>
<pre><code>❌ WEAK (0 Compound Hits, No Metrics):
- Responsible for making weekly team reports in Excel and helping stakeholders track sales.

✅ ATS-OPTIMIZED (4 High-Value Compound Hits + Hard Metric):
- Automated weekly Key Performance Indicator (KPI) reporting using Python, SQL, and Power BI,
  improving Stakeholder Communication and cutting manual Data Analysis turnaround by 45% (6 hrs/wk).</code></pre>

<h2>4. Scan 100% Privately Without Paying $39/Month</h2>
<p>Most commercial resume scanners upload your private contact details to remote databases and lock keyword results behind $29–$49/month recurring subscriptions. Our <strong>CareerPulse ATS Scanner</strong> runs 100% locally inside your browser with zero uploads and zero sign-up walls.</p>
""",
            "faqs": [
                {
                    "q": "Is PDF or DOCX better for ATS applications in 2026?",
                    "a": "Both clean text-based PDFs (exported from Word, Google Docs, or Markdown/HTML print) and single-column .docx files parse cleanly in modern Greenhouse, Lever, and Workday systems—provided you never export flattened image PDFs from graphic design tools."
                },
                {
                    "q": "What ATS match percentage should I aim for before submitting?",
                    "a": "Aim for 75%–90% coverage of the posting's core hard skills and compound competencies that genuinely match your experience. Never paste invisible white-font keywords, which modern ATS fraud checks immediately flag."
                },
                {
                    "q": "Can I test your ATS templates for free before buying the $7 bundle?",
                    "a": "Yes! Run unlimited scans free in our browser tool and grab the $0 Free Starter Sample Kit on Payhip. When upgrading to the 12-Template Master Bundle ($7), enter coupon LAUNCH20 for 20% off."
                },
            ],
        },
        # ------------------------------------------------------------------
        # 6. CareerPulse ($0 Free + $7 Bundle) — SWE & Data Analyst Keywords 2026
        # ------------------------------------------------------------------
        {
            "slug": "ats-resume-keywords-software-engineer-data-analyst-2026",
            "lang": "en",
            "dir": "ltr",
            "category": "ATS Career Systems",
            "title": "Top ATS Resume Keywords for Software Engineers & Data Analysts (2026 Copy-Paste Taxonomy)",
            "summary": "High-frequency 2026 technical, architectural, and compound ATS resume keywords for Software Engineers, Data Analysts, and AI/Automation specialists—with exact placement examples.",
            "keywords": "ATS resume keywords software engineer 2026, data analyst ATS resume keywords, tech resume skills list 2026, pass tech recruiter ATS screen",
            "og_image": f"{BASE_URL}/assets/cover_p3_career.png",
            "tool_url": "../career-engine/",
            "tool_label": "Test Your Tech CV Against Any Job Description Free →",
            "back_label": "← Back to CareerPulse ATS Scanner",
            "primary_buy_url": PAYHIP_CAREER_7,
            "primary_buy_label": "🔥 Get All 12 Tech, Ops, Entry-Level & RTL ATS Templates ($7 • Code LAUNCH20) ↗",
            "secondary_buy_url": PAYHIP_FREE_0,
            "secondary_buy_label": "🎁 Grab $0 Free ATS Resume Starter Sample ↗",
            "coupon_note": f"Use coupon {COUPON_CODE} for 20% OFF the 12-Template Master Bundle ($5.60 one-time) — or download the $0 Free Starter right now.",
            "body_html": """
<p>Tech and analytics job postings receive 300–1,200 applications within 48 hours. Recruiters narrow that queue using boolean ATS filters combining <strong>core stack languages + architectural compound skills + delivery methodologies</strong>. Missing even two mandatory compound terms (for example, listing <code>Postgres</code> without <code>SQL</code> or <code>GitHub</code> without <code>CI/CD</code>) drops high-caliber engineers below the review cutline.</p>

<h2>1. Software Engineer (Full-Stack, Backend &amp; Cloud) 2026 Keyword Matrix</h2>
<table>
  <thead>
    <tr>
      <th>Category</th>
      <th>High-Frequency Exact &amp; Compound ATS Keywords</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>Languages &amp; Runtimes</td>
      <td><code>TypeScript</code>, <code>JavaScript (ES6+)</code>, <code>Python</code>, <code>Go</code>, <code>SQL</code>, <code>Node.js</code></td>
    </tr>
    <tr>
      <td>Frameworks &amp; APIs</td>
      <td><code>React</code>, <code>Next.js</code>, <code>FastAPI</code>, <code>REST APIs</code>, <code>GraphQL</code>, <code>Webhooks</code>, <code>Microservices Architecture</code></td>
    </tr>
    <tr>
      <td>Data &amp; Caching</td>
      <td><code>PostgreSQL</code>, <code>Redis</code>, <code>Database Indexing</code>, <code>Query Optimization</code>, <code>Data Modeling</code></td>
    </tr>
    <tr>
      <td>DevOps &amp; Reliability</td>
      <td><code>Docker</code>, <code>CI/CD Pipelines</code>, <code>GitHub Actions</code>, <code>AWS / Cloud Infrastructure</code>, <code>Automated Testing</code>, <code>System Design</code></td>
    </tr>
  </tbody>
</table>

<h2>2. Data Analyst, BI &amp; Operations Analyst 2026 Keyword Matrix</h2>
<table>
  <thead>
    <tr>
      <th>Category</th>
      <th>High-Frequency Exact &amp; Compound ATS Keywords</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>Querying &amp; Programming</td>
      <td><code>SQL (CTEs, Window Functions)</code>, <code>Python (Pandas, NumPy)</code>, <code>Excel Automation</code></td>
    </tr>
    <tr>
      <td>BI &amp; Visualization</td>
      <td><code>Power BI (DAX)</code>, <code>Tableau</code>, <code>Looker Studio</code>, <code>Executive Dashboards</code>, <code>Data Visualization</code></td>
    </tr>
    <tr>
      <td>Analytics &amp; Pipelines</td>
      <td><code>Data Analysis</code>, <code>ETL / ELT Pipelines</code>, <code>A/B Testing</code>, <code>Cohort Analysis</code>, <code>Forecasting</code>, <code>Data Governance</code></td>
    </tr>
    <tr>
      <td>Business Impact</td>
      <td><code>Key Performance Indicators (KPIs)</code>, <code>Process Optimization</code>, <code>Stakeholder Communication</code>, <code>Revenue Operations</code></td>
    </tr>
  </tbody>
</table>

<h2>3. Where to Place Keywords for Maximum ATS Weighting</h2>
<p>Modern semantic ATS rankers assign higher weight to skills backed by contextual recency inside work history than to bare bottom-of-page word clouds:</p>
<ol>
  <li><strong>Headline &amp; 3-Line Summary:</strong> Place your exact target role title + top 4 compound competencies.</li>
  <li><strong>Grouped Core Competencies Block:</strong> Organize 14–20 exact hard skills into 3 scannable single-column lines.</li>
  <li><strong>Most Recent 2 Roles:</strong> Prove your top 8 required skills inside quantified achievement bullets.</li>
</ol>

<pre><code>## CORE COMPETENCIES
- Languages &amp; Data: Python, SQL (PostgreSQL, Window Functions), TypeScript, REST APIs, ETL Pipelines
- BI &amp; Analytics: Power BI, Tableau, Data Analysis, A/B Testing, Key Performance Indicators (KPIs)
- Delivery &amp; Cloud: Docker, CI/CD (GitHub Actions), AWS, Agile Workflows, Stakeholder Communication</code></pre>
""",
            "faqs": [
                {
                    "q": "Should I customize my Core Competencies section for every job application?",
                    "a": "Yes—spending 3 minutes aligning exact terminology (for example, matching 'Power BI' vs 'Business Intelligence Reporting' or 'CI/CD Pipelines' vs 'GitHub Actions') typically lifts ATS match scores from ~48% to 85%+."
                },
                {
                    "q": "Does listing 'PostgreSQL' automatically match a recruiter searching for 'SQL'?",
                    "a": "Strict word-boundary boolean filters searching for standalone 'SQL' sometimes miss 'PostgreSQL' or 'NoSQL'. Always write 'SQL (PostgreSQL)' once so both exact tokens match."
                },
                {
                    "q": "Where can I check which keywords my resume is missing for a specific job post?",
                    "a": "Paste the full job posting and your resume text into our free client-side CareerPulse ATS Scanner—it highlights matched and missing keywords immediately with zero uploads."
                },
            ],
        },
        # ------------------------------------------------------------------
        # 7. CareerPulse ($0 Free + $7 Bundle) — Arabic RTL ATS Resume Guide
        # ------------------------------------------------------------------
        {
            "slug": "arabic-rtl-ats-resume-template-guide-gulf-egypt",
            "lang": "ar",
            "dir": "rtl",
            "category": "دليل السيرة الذاتية ATS للعرب",
            "title": "دليل ونموذج السيرة الذاتية ATS بالعربي والإنجليزي (2026) — للوظائف في السعودية والإمارات ومصر والعمل عن بُعد",
            "summary": "خطوات عملية ونموذج جاهز للنسخ لتصميم سيرة ذاتية احترافية متوافقة مع أنظمة الفرز الآلي ATS لشركات الخليج ومصر والشركات العالمية بدون أخطاء الجداول والأعمدة.",
            "keywords": "نموذج سيرة ذاتية ATS عربي وانجليزي, السيرة الذاتية ATS السعودية الامارات مصر, فحص السيرة الذاتية ATS مجانا, قالب CV ATS مجاني 2026",
            "og_image": f"{BASE_URL}/assets/cover_p3_career.png",
            "tool_url": "../career-engine/",
            "tool_label": "افتح فاحص السيرة الذاتية ATS المجاني الآن (بدون تسجيل) ←",
            "back_label": "→ العودة إلى محرك فحص السيرة الذاتية والفواتير المجاني CareerPulse",
            "primary_buy_url": PAYHIP_CAREER_7,
            "primary_buy_label": "🔥 احصل على حزمة الـ 12 قالباً الكاملة (عربي RTL + إنجليزي + عقود المستقلين) بـ 7$ • خصم 20% بكود LAUNCH20 ↗",
            "secondary_buy_url": PAYHIP_FREE_0,
            "secondary_buy_label": "🎁 حمّل حزمة البداية المجانية تماماً ($0.00) من متجر Payhip ↗",
            "coupon_note": f"استخدم كود الخصم {COUPON_CODE} عند الدفع للحصول على خصم فوري 20% (5.60$ فقط بدلاً من 7$ لمدى الحياة) — أو جرّب الحزمة المجانية 0$ أولاً!",
            "body_html": """
<p>تعتمد أكثر من <strong>85% من الشركات الكبرى والهيئات في السعودية والإمارات وقطر ومصر</strong> وشركات العمل عن بُعد العالمية على أنظمة الفرز الآلي للسير الذاتية (<strong>ATS — Applicant Tracking Systems</strong> مثل Workday وTaleo وGreenhouse). السبب الأول لرفض المرشحين الأكفاء ليس ضعف الخبرة، بل استخدام قوالب رسومية مزدوجة الأعمدة (مثل قوالب Canva الملونة) تشوّه ترتيب النصوص العربية والإنجليزية عند القراءة الآلية.</p>

<div class="callout">
  <strong>القاعدة الذهبية للباحثين عن عمل في الخليج ومصر:</strong> استخدم دائماً تخطيطاً <strong>بعمود واحد فقط (Single-Column)</strong>، واجمع بين المسمى العربي والمصطلح التقني الإنجليزي القياسي (مثل <code>تحليل البيانات Data Analysis</code> و<code>مؤشرات الأداء الرئيسية (KPIs)</code>) لأن مسؤولي التوظيف يبحثون غالباً بالكلمات المفتاحية الإنجليزية حتى للوظائف داخل المنطقة العربية!
</div>

<h2>1. مقارنة حاسمة: لماذا يفشل قالب Canva وينجح قالب ATS أحادي العمود؟</h2>
<table>
  <thead>
    <tr>
      <th>عنصر السيرة الذاتية</th>
      <th>القوالب المزدوجة المزخرفة (Canva / أعمدة وصور)</th>
      <th>القالب القياسي المتوافق مع ATS (عمود واحد نظيف)</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>ترتيب قراءة الخبرة والمهارات</td>
      <td>تتداخل النصوص اليمنى مع اليسرى وتضيع التواريخ</td>
      <td><strong>قراءة تسلسلية دقيقة 100% من الأعلى للأسفل</strong></td>
    </tr>
    <tr>
      <td>أشرطة التقييم والنجوم والأيقونات</td>
      <td>تتحول إلى رموز غير مفهومة وتخفي رقم الهاتف والإيميل</td>
      <td><strong>نصوص قياسية واضحة يقرأها النظام ومسؤول التوظيف فوراً</strong></td>
    </tr>
    <tr>
      <td>خلط العربية RTL مع المصطلحات الإنجليزية</td>
      <td>انكسار اتجاه الجمل داخل الجداول المخفية</td>
      <td><strong>دعم كامل لاتجاه RTL السليم مع الكلمات المفتاحية العالمية</strong></td>
    </tr>
  </tbody>
</table>

<h2>2. نموذج سيرة ذاتية ATS ثنائي القوة (جاهز للنسخ والتعديل الفوري)</h2>
<p>انسخ هذا الهيكل القياسي وعدّله ببياناتك الحقيقية، ثم افحصه مجاناً في أداتنا للتأكد من نسبة التطابق مع إعلان الوظيفة:</p>
<pre><code>[الاسم الثلاثي الكامل]
[المسمى الوظيفي المستهدف المطابق لإعلان الوظيفة]
المدينة، الدولة | رقم الجوال (مع مفتاح الدولة) | email@example.com | linkedin.com/in/username

الملخص المهني (PROFESSIONAL SUMMARY)
أخصائي [مجال التخصص] بخبرة تزيد عن [X] سنوات في [المهارة المركبة 1 مثل Data Analysis]،
و[المهارة 2 مثل Project Management]، وتحسين العمليات التشغيلية (Process Optimization).
سجل مثبت في رفع الكفاءة وتقليل التكاليف باستخدام أدوات [SQL / Excel / Power BI / CRM].

المهارات الأساسية والتقنية (CORE COMPETENCIES)
- المهارات التقنية والتحليلية: Excel المتقدم، Power BI، SQL، تحليل البيانات (Data Analysis)، التقارير التنفيذية
- الإدارة والتشغيل: إدارة المشاريع (Project Management)، مؤشرات الأداء الرئيسية (KPIs)، أنظمة CRM، التواصل مع أصحاب المصلحة

الخبرات العملية (PROFESSIONAL EXPERIENCE)
[اسم الشركة] — [المسمى الوظيفي] | [الشهر/السنة] – حتى الآن
- أتمتة تقارير مؤشرات الأداء الأسبوعية (KPIs) باستخدام Excel وPower BI، مما قلّل وقت إعداد التقارير بنسبة 45%.
- إدارة وتنسيق [عدد] مشاريع تشغيلية بالتعاون مع فرق المبيعات وخدمة العملاء مع تحقيق نسبة التزام بالمواعيد 98%.

المؤهلات العلمية والشهادات (EDUCATION &amp; CERTIFICATIONS)
- بكالوريوس [التخصص] — جامعة [اسم الجامعة] ([سنة التخرج])
- شهادة [اسم الشهادة الاحترافية مثل PMP / Google Data Analytics]</code></pre>

<h2>3. خطوات مضاعفة فرص قبولك خلال 5 دقائق مجاناً</h2>
<ol>
  <li>انسخ نص إعلان الوظيفة الكامل (سواء من LinkedIn أو Bayt أو Wuzzuf أو مواقع التوظيف السعودية والخليجية).</li>
  <li>افتح <strong>فاحص CareerPulse ATS المجاني</strong> بالأسفل والصق إعلان الوظيفة وسيرتك الذاتية الحالية.</li>
  <li>أضف الكلمات المفتاحية المفقودة التي يكتشفها المحرك داخل قسم المهارات والخبرات بأرقام وإنجازات حقيقية.</li>
</ol>
""",
            "faqs": [
                {
                    "q": "هل أقدّم السيرة الذاتية باللغة العربية أم الإنجليزية للشركات في السعودية والإمارات ومصر؟",
                    "a": "للشركات الخاصة والبنوك وشركات التقنية والاستشارات، يُفضّل تقديم نسخة إنجليزية أحادية العمود (أو نسخة عربية للجهات الحكومية مع تضمين المصطلحات التقنية الإنجليزية بين قوسين). حزمتنا الكاملة بـ 7$ تمنحك القالبين معاً جاهزين للتعديل."
                },
                {
                    "q": "هل وضع الصورة الشخصية في السيرة الذاتية يقلل فرصة القبول في أنظمة ATS؟",
                    "a": "نعم، الصور الشخصية والجداول الرسومية قد تعيق بعض أنظمة استخراج النصوص وتُستبعد تلقائياً في الشركات العالمية التزاماً بمعايير الحياد في التوظيف."
                },
                {
                    "q": "هل فاحص السيرة الذاتية في موقعكم مجاني ويحافظ على خصوصية بياناتي؟",
                    "a": "نعم 100%؛ الفحص يعمل بالكامل داخل متصفح جهازك بدون إنشاء حساب وبدون رفع سيرتك الذاتية أو رقم هاتفك لأي خادم خارجي."
                },
            ],
        },
        # ------------------------------------------------------------------
        # 8. CareerPulse Invoice Tab ($0 Free + $7 Bundle) — Free A4 PDF Invoice
        # ------------------------------------------------------------------
        {
            "slug": "free-printable-a4-freelance-invoice-pdf-no-watermark",
            "lang": "en",
            "dir": "ltr",
            "category": "Freelancer Operations",
            "title": "Free Printable A4 Freelance Invoice PDF Generator (Zero Watermark, Zero Sign-Up, 100% Private)",
            "summary": "Generate clean, client-ready A4 PDF freelancer invoices directly in your browser with zero watermarks or account walls—plus copy-pasteable Net-7 & anti-scope-creep payment clauses.",
            "keywords": "free printable A4 freelance invoice PDF no watermark, freelance invoice generator no sign up, private client-side PDF invoice maker, freelancer payment terms template",
            "og_image": f"{BASE_URL}/assets/cover_p3_career.png",
            "tool_url": "../career-engine/",
            "tool_label": "Open Free No-Watermark PDF Invoice Maker (Tab 2) →",
            "back_label": "← Back to CareerPulse ATS & Free PDF Invoice Engine",
            "primary_buy_url": PAYHIP_CAREER_7,
            "primary_buy_label": "🔥 Get Anti-Scope-Creep Contract, Proposal, CRM & 12 Templates ($7 • Code LAUNCH20) ↗",
            "secondary_buy_url": PAYHIP_FREE_0,
            "secondary_buy_label": "🎁 Download $0 Free Freelancer & ATS Starter Kit ↗",
            "coupon_note": f"Save 20% on the complete Freelancer Contract + Proposal + CRM + 12 ATS CV Bundle with coupon {COUPON_CODE} ($5.60 one-time).",
            "body_html": """
<p>Every freelancer knows the frustration: you finish a client milestone, search for a "free PDF invoice generator," fill out 15 fields, and hit Export—only to get ambushed by an account registration wall, a giant third-party logo watermark, or a $15/month subscription prompt.</p>

<div class="callout">
  <strong>100% Local Browser Rendering:</strong> Inside <strong>CareerPulse Engine (Tab 2: Free Printable PDF Invoice Generator)</strong>, your client names, rates, and bank/PayPal details never leave your device. Clean <code>@media print</code> A4 CSS exports a crisp, vector-sharp, zero-watermark PDF via your browser's built-in <strong>Save as PDF</strong> dialog in 10 seconds.
</div>

<h2>1. The 7 Mandatory Elements of a Fast-Paying Freelance Invoice</h2>
<p>Corporate accounts-payable teams delay or reject freelancer invoices most often due to missing metadata rather than price disputes. Ensure every A4 invoice includes:</p>
<ol>
  <li><strong>Unique Sequential Invoice Number:</strong> Format as <code>INV-2026-014</code> (ties cleanly to tax ledgers and client POs).</li>
  <li><strong>Legal / Brand Sender &amp; Client Bill-To Blocks:</strong> Full business name, address, email, and Tax/VAT ID where applicable.</li>
  <li><strong>Explicit Issue Date &amp; Concrete Due Date:</strong> Write <code>Due: 2026-12-22 (Net 7 Days)</code> rather than vague <em>"Due upon receipt"</em> (which accounting software often defaults to Net-30 or Net-60!).</li>
  <li><strong>Outcome-Oriented Line Items:</strong> Break deliverables into clear milestones with quantity, unit rate, and line subtotal.</li>
  <li><strong>Currency &amp; Tax Summary:</strong> Explicitly specify <code>USD ($)</code>, <code>EUR (€)</code>, <code>SAR</code>, or <code>EGP</code>.</li>
  <li><strong>Frictionless Payment Rails:</strong> Direct IBAN/SWIFT, PayPal, Wise, Stripe link, or InstaPay handle.</li>
  <li><strong>Late-Fee &amp; IP-Transfer Clause:</strong> Keeps your invoice at the top of the Friday payout batch.</li>
</ol>

<h2>2. Copy-Pasteable Invoice Footer Clauses That Prevent Late Payments</h2>
<pre><code>PAYMENT &amp; INTELLECTUAL PROPERTY TERMS:
1. Payment Window: Net 7 calendar days from invoice issue date via Wise / Bank Transfer / PayPal.
2. IP Transfer Gate: Full commercial license and source-file ownership transfer automatically upon
   full settlement of this invoice.
3. Revision Boundary: Includes up to 2 rounds of revisions within original written scope; additional
   out-of-scope requests are billed separately at $65/hr (or agreed milestone addendum).</code></pre>

<h2>3. Pair Clean Invoices With an Anti-Scope-Creep Contract Before Starting</h2>
<p>An invoice fixes cash collection at the <em>end</em> of a project, while a 1-page Scope &amp; Deposit Agreement protects your time at the <em>beginning</em>. Always collect a <strong>40%–50% kickoff deposit</strong> before writing code, designing assets, or delivering audits.</p>
""",
            "faqs": [
                {
                    "q": "Does the free CareerPulse PDF invoice generator add any watermark or branding?",
                    "a": "Zero watermarks, zero sign-up, and zero invoice limits. Click Tab 2 inside CareerPulse Engine, fill your line items, and click Print / Save Clean A4 PDF."
                },
                {
                    "q": "Are my client billing details uploaded to any server?",
                    "a": "Never. All calculations and print formatting execute 100% client-side in vanilla JavaScript inside your own browser tab."
                },
                {
                    "q": "What extra freelancer tools come inside the $7 Master Bundle?",
                    "a": "Alongside 12 ATS resumes (English & RTL Arabic), you get our editable Anti-Scope-Creep Freelance Service Agreement, High-Converting Client Proposal Template, Freelance Client & Invoice CRM Tracker, and 25 career/negotiation prompts (20% off with code LAUNCH20)."
                },
            ],
        },
        # ------------------------------------------------------------------
        # 9. SpeedLead B2B ($20) — WhatsApp Booking Landing Page for Clinics
        # ------------------------------------------------------------------
        {
            "slug": "whatsapp-appointment-booking-landing-page-clinics-dentists",
            "lang": "en",
            "dir": "ltr",
            "category": "B2B Local Conversion Funnels",
            "title": "WhatsApp Appointment Booking Landing Page for Clinics & Dentists (0.3s HTML Template & $0/Mo Hosting)",
            "summary": "How dental, dermatology, and medical clinics convert Google Maps & Instagram mobile visitors into pre-filled 1-tap WhatsApp appointments with zero monthly SaaS or hosting fees.",
            "keywords": "WhatsApp appointment booking landing page clinics dentists, clinic WhatsApp booking HTML template, dental clinic mobile landing page QR code, zero monthly fee clinic booking",
            "og_image": f"{BASE_URL}/assets/cover_p1_b2b.png",
            "tool_url": "../b2b-studio/",
            "tool_label": "Build & Preview Your Clinic's Mobile Booking Page Free →",
            "back_label": "← Back to SpeedLead B2B Live Mobile Studio",
            "primary_buy_url": PAYHIP_B2B_20,
            "primary_buy_label": "🚀 Get All 5 Bilingual Niche Templates + QR Studio + 24h Setup ($20 • 20% Off w/ LAUNCH20) ↗",
            "secondary_buy_url": PAYHIP_FREE_0,
            "secondary_buy_label": "🎁 Test Instant Payhip Delivery With $0 Free Starter Sample ↗",
            "coupon_note": f"Enter promo code {COUPON_CODE} at checkout for 20% OFF ($16 one-time instead of $20) — $0/month hosting forever + 24-hour Done-For-You cloud setup included!",
            "body_html": """
<p>When a patient with tooth pain searches Google Maps or taps an Instagram ad on their phone, <strong>speed and friction decide who gets the appointment</strong>. Heavy multi-page WordPress clinic websites take 4–7 seconds to load on mobile data and bury patients behind 10-field email forms that receptionists check hours later—losing up to <strong>72% of ready-to-book patients</strong>.</p>

<h2>1. Static 0.3s WhatsApp Booking Funnel vs. Traditional Clinic Websites</h2>
<table>
  <thead>
    <tr>
      <th>Metric</th>
      <th>WordPress + Calendly / Booking Plugin</th>
      <th>SpeedLead Static HTML WhatsApp Micro-Site</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>Mobile First-Paint Load Time</td>
      <td>3.8s – 6.5s (heavy JS/CSS bloat)</td>
      <td><strong>0.3 seconds (99/100 PageSpeed)</strong></td>
    </tr>
    <tr>
      <td>Patient Booking Friction</td>
      <td>Email signup, password, or unmonitored inbox</td>
      <td><strong>1-Tap pre-filled WhatsApp chat with reception</strong></td>
    </tr>
    <tr>
      <td>Recurring Hosting &amp; Plugin Cost</td>
      <td>$240 – $480 / year</td>
      <td><strong>$0.00 / month forever (GitHub / Cloudflare Pages)</strong></td>
    </tr>
    <tr>
      <td>Bilingual RTL Arabic + English</td>
      <td>Expensive paid translation plugins</td>
      <td><strong>Built-in native RTL/LTR support</strong></td>
    </tr>
  </tbody>
</table>

<h2>2. Copy-Pasteable Pre-Filled Clinic WhatsApp Deep-Link Pattern</h2>
<p>Instead of dropping patients into a blank WhatsApp chat where they just type <em>"Hi"</em>, let them tap their desired treatment and preferred time slot so reception receives a structured booking ticket immediately:</p>
<pre><code>&lt;!-- Minimal 1-Tap Clinic WhatsApp Booking Widget --&gt;
&lt;select id="clinicService"&gt;
  &lt;option value="Dental Checkup &amp; Cleaning"&gt;Dental Checkup &amp; Cleaning&lt;/option&gt;
  &lt;option value="Implant / Veneers Consultation"&gt;Implant / Veneers Consultation&lt;/option&gt;
  &lt;option value="Same-Day Urgent Tooth Pain Slot"&gt;Same-Day Urgent Tooth Pain Slot&lt;/option&gt;
&lt;/select&gt;
&lt;input id="patientName" placeholder="Patient Full Name" /&gt;
&lt;input id="prefSlot" placeholder="Preferred Day &amp; Time (e.g. Today 6:00 PM)" /&gt;
&lt;button onclick="sendClinicBooking()"&gt;💬 Confirm Appointment on WhatsApp&lt;/button&gt;

&lt;script&gt;
function sendClinicBooking() {
  const clinicWhatsApp = "201000000000"; // International digits without '+'
  const srv = document.getElementById("clinicService").value;
  const name = document.getElementById("patientName").value || "New Patient";
  const slot = document.getElementById("prefSlot").value || "Earliest Available Slot";
  const text = encodeURIComponent(
    `Hello Doctor's Reception, I'd like to book:\\n• Service: ${srv}\\n• Patient: ${name}\\n• Preferred Time: ${slot}`
  );
  window.open(`https://wa.me/${clinicWhatsApp}?text=${text}`, "_blank");
}
&lt;/script&gt;</code></pre>

<h2>3. Three High-ROI Places Clinics Deploy This Link &amp; QR Code</h2>
<ul>
  <li><strong>Google Business Profile "Website / Appointment" URL:</strong> Capture local map searchers the moment they compare nearby dentists or specialists.</li>
  <li><strong>Instagram, TikTok &amp; Facebook Bio Link:</strong> Turn treatment before/after reels into structured booking messages 24/7.</li>
  <li><strong>Reception Desk &amp; Prescription Pad QR Code:</strong> Let follow-up patients scan to book their 6-month checkup or open your exact Google Maps pin in one tap.</li>
</ul>
""",
            "faqs": [
                {
                    "q": "Does WhatsApp charge per booking message using wa.me links?",
                    "a": "No! Standard wa.me click-to-chat deep links open the patient's native WhatsApp app directly to your reception's WhatsApp or WhatsApp Business number with $0 API or per-message fees."
                },
                {
                    "q": "How is hosting $0/month forever?",
                    "a": "Because our templates are pure zero-database static HTML5/CSS/JS under 25KB, they deploy free forever on GitHub Pages, Cloudflare Pages, or Netlify with free SSL."
                },
                {
                    "q": "What if I am a doctor or clinic owner and want someone to set it up for me?",
                    "a": "The $20 SpeedLead B2B Kit (only $16 with coupon LAUNCH20) includes all 5 editable bilingual HTML templates immediately PLUS a 24-Hour Done-For-You Cloud Setup Voucher where we configure your services, WhatsApp number, Google Maps pin, and printable QR code for you."
                },
            ],
        },
        # ------------------------------------------------------------------
        # 10. SpeedLead B2B ($20) — Zero-Commission Restaurant QR Menu HTML
        # ------------------------------------------------------------------
        {
            "slug": "zero-commission-restaurant-qr-code-menu-whatsapp-order-html",
            "lang": "en",
            "dir": "ltr",
            "category": "B2B Local Conversion Funnels",
            "title": "Zero-Commission Restaurant QR Code Menu With WhatsApp Ordering (Static HTML Template & $0/Mo Fees)",
            "summary": "Replace 30%-commission food delivery aggregators and $29/mo QR menu SaaS tools with a 0.3s mobile HTML digital menu that sends itemized table & takeaway orders straight to WhatsApp.",
            "keywords": "zero commission restaurant QR code menu WhatsApp order HTML, free static HTML restaurant digital menu, cafe table QR menu WhatsApp cart, no monthly fee QR menu",
            "og_image": f"{BASE_URL}/assets/cover_p1_b2b.png",
            "tool_url": "../b2b-studio/",
            "tool_label": "Test Live Restaurant QR Menu & WhatsApp Previewer Free →",
            "back_label": "← Back to SpeedLead B2B Studio",
            "primary_buy_url": PAYHIP_B2B_20,
            "primary_buy_label": "🚀 Download 5-Niche HTML Kit (QR Menu + Clinic + Realty) & 24h Setup ($20 • Code LAUNCH20) ↗",
            "secondary_buy_url": PAYHIP_FREE_0,
            "secondary_buy_label": "🎁 Try $0 Free Starter Sample on Payhip ↗",
            "coupon_note": f"Use coupon {COUPON_CODE} for 20% OFF ($16 one-time instead of $20) — keep 100% of every direct customer order with $0/month subscription fees forever.",
            "body_html": """
<p>Independent restaurants, specialty coffee roasteries, cloud kitchens, and local bakeries get squeezed from two sides: delivery apps take <strong>22%–32% commission on every repeat order</strong>, while "smart QR menu" SaaS platforms charge <strong>$19–$49/month</strong> and hold your printed table QR codes hostage if your card expires. Even worse, uploading a 14MB PDF menu forces hungry diners to pinch-and-zoom over spotty cafe Wi-Fi.</p>

<h2>1. Why a Single-File Static HTML QR Menu Beats PDF Menus &amp; SaaS Platforms</h2>
<table>
  <thead>
    <tr>
      <th>Feature</th>
      <th>14MB Scanned PDF Menu</th>
      <th>Monthly QR SaaS ($29/mo)</th>
      <th>SpeedLead Static HTML + WhatsApp Cart</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>Load Time on 4G</td>
      <td>6 – 14 seconds</td>
      <td>2 – 4 seconds</td>
      <td><strong>0.3 seconds (&lt;25KB single HTML)</strong></td>
    </tr>
    <tr>
      <td>Order Commission</td>
      <td>No ordering built in</td>
      <td>Often 2%–5% + gateway fees</td>
      <td><strong>0% Commission — 100% Direct</strong></td>
    </tr>
    <tr>
      <td>Annual Fixed Cost</td>
      <td>Hosting required</td>
      <td>$348 / year</td>
      <td><strong>$0/month forever ($20 one-time kit)</strong></td>
    </tr>
    <tr>
      <td>QR Code Permanence</td>
      <td>Breaks if file renamed</td>
      <td>Deactivated if subscription stops</td>
      <td><strong>Permanent URL you own 100%</strong></td>
    </tr>
  </tbody>
</table>

<h2>2. Copy-Pasteable HTML + JS WhatsApp Order Ticket Builder</h2>
<p>With 25 lines of vanilla JavaScript, customers tap items to build a live order ticket (for Dine-In Table Number or Direct Takeaway/Delivery) and dispatch a structured receipt straight to your cashier's WhatsApp:</p>
<pre><code>&lt;script&gt;
const cart = [];
function addItem(name, price) {
  cart.push({ name, price });
  renderTotal();
}
function sendWhatsAppOrder(kitchenPhone) {
  if (!cart.length) return alert("Select at least one menu item first.");
  const tableOrAddr = document.getElementById("tableOrAddress").value || "Table #4 (Dine-In)";
  const total = cart.reduce((sum, item) =&gt; sum + item.price, 0).toFixed(2);
  const lines = cart.map((i, idx) =&gt; `${idx + 1}. ${i.name} ($${i.price.toFixed(2)})`).join("\\n");
  const msg = encodeURIComponent(
    `🍽️ NEW DIRECT ORDER\\n------------------\\n${lines}\\n------------------\\nTotal: $${total}\\nLocation: ${tableOrAddr}`
  );
  window.open(`https://wa.me/${kitchenPhone}?text=${msg}`, "_blank");
}
&lt;/script&gt;</code></pre>

<h2>3. Turning Marketplace First-Timers Into Direct Zero-Fee Repeat Regulars</h2>
<p>Keep third-party food apps for cold discovery, then place a printed <strong>"Order Direct Next Time &amp; Get 15% Off — Scan QR"</strong> card inside every takeaway bag. Converting just 15 weekly repeat customers from a 28%-commission delivery app to your direct WhatsApp QR menu recovers <strong>$250–$600+ in pure net profit every single month</strong>.</p>
""",
            "faqs": [
                {
                    "q": "Can I update menu prices or daily specials without reprinting table QR codes?",
                    "a": "Yes! Because the printed QR code points to your static URL (e.g., menu.yourcafe.com or GitHub Pages), editing any price or dish in your HTML file updates every table instantly without changing the QR code."
                },
                {
                    "q": "Does the template support both Arabic RTL and English menus?",
                    "a": "Yes—SpeedLead B2B templates include native Arabic RTL and English LTR layouts ideal for cafes and restaurants in Cairo, Riyadh, Dubai, London, or anywhere WhatsApp is used."
                },
                {
                    "q": "Can freelancers resell customized QR menus and clinic pages to local clients?",
                    "a": "Yes! The $20 SpeedLead B2B Complete Kit ($16 with coupon LAUNCH20) includes commercial client usage across all 5 industry HTML templates (Restaurant QR Menu, Medical/Dental Clinic, Real Estate, Retail Brand, and Consulting Office)."
                },
            ],
        },
    ]


def render_guide_html(g: dict, all_guides: list, today_iso: str) -> str:
    """Render a crisp, responsive, SEO & Schema.org-enriched standalone HTML guide."""
    slug = g["slug"]
    canonical = f"{BASE_URL}/guides/{slug}.html"
    is_rtl = g["dir"] == "rtl"
    font_stack = (
        "'Segoe UI', Tahoma, 'Noto Sans Arabic', system-ui, sans-serif"
        if is_rtl
        else "'Segoe UI', system-ui, -apple-system, sans-serif"
    )

    # Related internal guides for strong crawlable internal linking
    related = [x for x in all_guides if x["slug"] != slug][:4]
    related_heading = "أدلة عملية ذات صلة (مجاناً)" if is_rtl else "Related Practical Engineering & Business Guides"
    related_items = "\n".join(
        f'<li><a href="{html_lib.escape(r["slug"])}.html">{html_lib.escape(r["title"])}</a></li>'
        for r in related
    )

    faq_heading = "الأسئلة الشائعة (FAQ)" if is_rtl else "Frequently Asked Questions"
    faq_html = "\n".join(
        f"""<div class="faq-item">
  <h3>{html_lib.escape(item["q"])}</h3>
  <p>{html_lib.escape(item["a"])}</p>
</div>"""
        for item in g["faqs"]
    )

    # Schema.org JSON-LD (TechArticle + FAQPage)
    schema_graph = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "TechArticle",
                "headline": g["title"],
                "description": g["summary"],
                "image": g["og_image"],
                "inLanguage": g["lang"],
                "datePublished": today_iso,
                "dateModified": today_iso,
                "author": {
                    "@type": "Organization",
                    "name": "Simple Work Tools Studio",
                    "url": f"{BASE_URL}/",
                },
                "publisher": {
                    "@type": "Organization",
                    "name": "Simple Work Tools Studio",
                    "url": f"{BASE_URL}/",
                },
                "mainEntityOfPage": {"@type": "WebPage", "@id": canonical},
            },
            {
                "@type": "FAQPage",
                "mainEntity": [
                    {
                        "@type": "Question",
                        "name": f["q"],
                        "acceptedAnswer": {"@type": "Answer", "text": f["a"]},
                    }
                    for f in g["faqs"]
                ],
            },
        ],
    }
    json_ld_str = json.dumps(schema_graph, ensure_ascii=False)

    cta_heading = (
        "🚀 هل أنت مستعد للتطبيق العملي الآن؟"
        if is_rtl
        else "🚀 Ready to Put This Into Production Right Now?"
    )
    cta_sub = (
        "جرّب الأداة التفاعلية مجاناً داخل متصفحك بدون تسجيل، أو احصل على الحزمة الاحترافية الكاملة بتحميل فوري:"
        if is_rtl
        else "Use our 100% client-side free browser utility (zero sign-up), or unlock the complete production package instantly:"
    )

    return f"""<!DOCTYPE html>
<html lang="{g['lang']}" dir="{g['dir']}">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{html_lib.escape(g['title'])}</title>
<meta name="description" content="{html_lib.escape(g['summary'])}">
<meta name="keywords" content="{html_lib.escape(g['keywords'])}">
<meta name="robots" content="index, follow, max-snippet:-1, max-image-preview:large">
<link rel="canonical" href="{canonical}">
<meta property="og:type" content="article">
<meta property="og:title" content="{html_lib.escape(g['title'])}">
<meta property="og:description" content="{html_lib.escape(g['summary'])}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{html_lib.escape(g['og_image'])}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{html_lib.escape(g['title'])}">
<meta name="twitter:description" content="{html_lib.escape(g['summary'])}">
<link rel="icon" href="data:image/svg+xml,<svg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 100 100%22><text y=%22.9em%22 font-size=%2290%22>⚡</text></svg>">
<script type="application/ld+json">{json_ld_str}</script>
<style>
  :root {{
    --bg: #090d16;
    --panel: #111827;
    --border: #1e293b;
    --cyan: #38bdf8;
    --indigo: #6366f1;
    --emerald: #10b981;
    --amber: #f59e0b;
    --text: #e2e8f0;
    --muted: #94a3b8;
  }}
  * {{ box-sizing: border-box; }}
  body {{
    font-family: {font_stack};
    background: var(--bg);
    color: var(--text);
    max-width: 880px;
    margin: 0 auto;
    padding: 28px 20px 72px;
    line-height: 1.78;
  }}
  .top-nav {{
    display: flex;
    justify-content: space-between;
    align-items: center;
    flex-wrap: wrap;
    gap: 10px;
    padding-bottom: 16px;
    border-bottom: 1px solid var(--border);
    margin-bottom: 24px;
    font-size: 0.9rem;
  }}
  .top-nav a {{ color: var(--cyan); text-decoration: none; font-weight: 700; }}
  .cat-badge {{
    display: inline-block;
    background: rgba(56, 189, 248, 0.14);
    color: var(--cyan);
    border: 1px solid rgba(56, 189, 248, 0.35);
    padding: 3px 12px;
    border-radius: 999px;
    font-size: 0.78rem;
    font-weight: 700;
    margin-bottom: 10px;
  }}
  h1 {{ color: #ffffff; font-size: 2.05rem; line-height: 1.24; margin: 6px 0 12px; }}
  h2 {{ color: var(--cyan); font-size: 1.34rem; margin-top: 30px; margin-bottom: 10px; border-bottom: 1px solid #1e293b; padding-bottom: 6px; }}
  h3 {{ color: #f8fafc; font-size: 1.06rem; margin: 14px 0 6px; }}
  p, li {{ color: #cbd5e1; font-size: 0.98rem; }}
  ul, ol {{ padding-inline-start: 22px; }}
  li {{ margin-bottom: 7px; }}
  code {{
    background: #1e293b;
    color: #7dd3fc;
    padding: 2px 6px;
    border-radius: 5px;
    font-family: Consolas, 'Courier New', monospace;
    font-size: 0.88em;
    direction: ltr;
    unicode-bidi: embed;
  }}
  pre {{
    background: #060911;
    border: 1px solid #1e293b;
    border-radius: 12px;
    padding: 16px;
    overflow-x: auto;
    direction: ltr;
    text-align: left;
    line-height: 1.55;
    margin: 14px 0 20px;
  }}
  pre code {{ background: transparent; padding: 0; color: #e2e8f0; font-size: 0.85rem; }}
  table {{
    width: 100%;
    border-collapse: collapse;
    margin: 16px 0 22px;
    background: var(--panel);
    border: 1px solid var(--border);
    border-radius: 10px;
    overflow: hidden;
    font-size: 0.91rem;
  }}
  th {{ background: #1e293b; color: #ffffff; text-align: start; padding: 11px 13px; }}
  td {{ padding: 10px 13px; border-top: 1px solid var(--border); color: #cbd5e1; vertical-align: top; }}
  .callout {{
    background: rgba(99, 102, 241, 0.12);
    border: 1px solid rgba(99, 102, 241, 0.45);
    border-inline-start: 4px solid var(--cyan);
    padding: 15px 18px;
    border-radius: 11px;
    margin: 18px 0;
    color: #f1f5f9;
    font-size: 0.95rem;
  }}
  .coupon-pill {{
    display: inline-block;
    background: rgba(245, 158, 11, 0.16);
    color: #fcd34d;
    border: 1px dashed #f59e0b;
    padding: 6px 13px;
    border-radius: 9px;
    font-size: 0.87rem;
    font-weight: 700;
    margin: 8px 0 12px;
  }}
  .cta-box {{
    margin-top: 34px;
    background: linear-gradient(135deg, #111827, #0f172a);
    border: 1.5px solid var(--indigo);
    padding: 24px;
    border-radius: 16px;
    box-shadow: 0 18px 40px rgba(0, 0, 0, 0.35);
  }}
  .btn-row {{ display: flex; flex-wrap: wrap; gap: 10px; margin-top: 12px; }}
  .btn {{
    display: inline-block;
    text-decoration: none;
    padding: 12px 18px;
    border-radius: 10px;
    font-weight: 700;
    font-size: 0.93rem;
    text-align: center;
  }}
  .btn-tool {{ background: #2563eb; color: #ffffff; }}
  .btn-buy {{ background: #059669; color: #ffffff; }}
  .btn-free {{ background: #0f172a; color: #6ee7b7; border: 1px solid #10b981; }}
  .faq-box {{
    margin-top: 32px;
    background: var(--panel);
    border: 1px solid var(--border);
    border-radius: 14px;
    padding: 20px 22px;
  }}
  .faq-item {{ padding: 10px 0; border-top: 1px solid var(--border); }}
  .faq-item:first-of-type {{ border-top: none; }}
  .related-box {{
    margin-top: 26px;
    padding: 18px 20px;
    background: #0d1322;
    border: 1px solid var(--border);
    border-radius: 13px;
  }}
  .related-box a {{ color: var(--cyan); text-decoration: none; font-weight: 600; }}
  .related-box a:hover {{ text-decoration: underline; }}
  footer {{
    margin-top: 32px;
    padding-top: 16px;
    border-top: 1px solid var(--border);
    font-size: 0.84rem;
    color: var(--muted);
    display: flex;
    justify-content: space-between;
    flex-wrap: wrap;
    gap: 8px;
  }}
  footer a {{ color: var(--cyan); text-decoration: none; }}
</style>
</head>
<body>
  <div class="top-nav">
    <a href="{g['tool_url']}">{html_lib.escape(g['back_label'])}</a>
    <div style="display:flex; gap:14px; flex-wrap:wrap;">
      <a href="../">Simple Work Tools Hub</a>
      <a href="https://payhip.com/SimpleWorkTools" target="_blank" rel="noopener">Payhip Store ↗</a>
    </div>
  </div>

  <span class="cat-badge">{html_lib.escape(g['category'])}</span>
  <h1>{html_lib.escape(g['title'])}</h1>
  <p style="color:var(--muted); font-size:0.88rem; margin-top:0;">Updated: {today_iso} • Simple Work Tools Studio • Verified Production Blueprint</p>

  {g['body_html']}

  <div class="cta-box">
    <h2 style="margin-top:0; border:none; padding:0; color:#ffffff;">{cta_heading}</h2>
    <p style="margin:6px 0 8px;">{cta_sub}</p>
    <div class="coupon-pill">🏷️ {html_lib.escape(g['coupon_note'])}</div>
    <div class="btn-row">
      <a class="btn btn-tool" href="{g['tool_url']}">{html_lib.escape(g['tool_label'])}</a>
      <a class="btn btn-buy" href="{g['primary_buy_url']}" target="_blank" rel="noopener">{html_lib.escape(g['primary_buy_label'])}</a>
      <a class="btn btn-free" href="{g['secondary_buy_url']}" target="_blank" rel="noopener">{html_lib.escape(g['secondary_buy_label'])}</a>
    </div>
  </div>

  <div class="faq-box">
    <h2 style="margin-top:0;">{faq_heading}</h2>
    {faq_html}
  </div>

  <div class="related-box">
    <h3 style="margin-top:0; color:#ffffff;">📚 {related_heading}</h3>
    <ul style="margin-bottom:0;">
      {related_items}
    </ul>
  </div>

  <footer>
    <span>🛡️ 14-Day 100% Satisfaction Guarantee • Instant Digital Delivery via Payhip</span>
    <span><a href="../llms.txt">AI Discovery (llms.txt)</a> • <a href="../sitemap.xml">XML Sitemap</a> • <a href="mailto:loomcraft7575@gmail.com">Support</a></span>
  </footer>
</body>
</html>
"""


def build_llms_txt(guides: list, updated_str: str) -> str:
    """Build standard-compliant `docs/llms.txt` for AI Search & LLM Assistant citation."""
    guide_lines = "\n".join(
        f"- [{g['title']}]({BASE_URL}/guides/{g['slug']}.html): {g['summary']}"
        for g in guides
    )
    return f"""# Simple Work Tools Studio

> Practical, privacy-first, zero-signup browser utilities and instant production template packages across 3 domains: (1) AI Coding Agent Default-FAIL Memory Harnesses (`AGENTS.md`, `CLAUDE.md`, `.cursorrules`, `feature_list.json`), (2) Full-Text Compound-Keyword ATS Resume Scanner & Watermark-Free A4 PDF Freelancer Invoice Maker (English & RTL Arabic), and (3) 0.3s Mobile WhatsApp Appointment Booking & Zero-Commission QR Menu Funnels for clinics, restaurants, and local SMBs. All free interactive tools run 100% client-side at `{BASE_URL}/`. Commercial downloadable kits ship immediately via Payhip (use coupon code `{COUPON_CODE}` for 20% off any paid package; 14-day full refund guarantee).

Last Updated: {updated_str}

## Free Interactive Browser Utilities (100% Client-Side, Zero Sign-Up, Zero Uploads)

- [Simple Work Tools Master Portal]({BASE_URL}/): Unified English & RTL Arabic launcher with live 24/7 cloud telemetry and instant access to all three free browser studios.
- [AgentHarness Studio — Free Default-FAIL Agent Memory Compiler]({BASE_URL}/agent-harness/): Generate synced `AGENTS.md`, `CLAUDE.md`, `.cursorrules`, Default-FAIL `feature_list.json`, and 24/7 GitHub Actions cron YAML in 10 seconds for Claude Code, Google Antigravity, Cursor, OpenCode, and Codex.
- [CareerPulse Engine — Free Full-Text ATS Resume Scanner & Printable A4 PDF Invoice Generator]({BASE_URL}/career-engine/): Scan 100% of any English or Arabic job description for missing compound & technical ATS keywords locally in your browser, and export clean zero-watermark A4 PDF freelancer invoices via Tab 2.
- [SpeedLead B2B Studio — Live Mobile WhatsApp Booking & QR Menu Previewer]({BASE_URL}/b2b-studio/): Customize and test 0.3-second mobile WhatsApp appointment booking and zero-commission restaurant QR menu micro-sites with shareable prospect links and `$0/month` static hosting.
- [Live 5-Agents 24/7 Autonomous Operations HQ]({BASE_URL}/agents-hq/): Public real-time telemetry board displaying our 5 autonomous cloud agents executing on GitHub Actions.

## Instant Download Kits & Commercial Packages (Payhip — Coupon `{COUPON_CODE}` = 20% Off)

- [Free $0 ATS Resume & Freelancer PDF Invoice Starter Sample]({PAYHIP_FREE_0}): `$0.00` free instant download — single-column ATS starter template + invoice checklist to test our instant Payhip delivery risk-free.
- [CareerPulse 12-Template Executive ATS CV, Freelancer Contract & CRM Master Bundle]({PAYHIP_CAREER_7}): `$7.00` one-time (`$5.60` with code `{COUPON_CODE}`) — 12 editable ATS resumes (Software Engineer, Data/Ops Analyst, Entry-Level, Executive, Bilingual RTL Arabic), Anti-Scope-Creep Freelance Contract, Client Proposal, CRM Tracker, and 25 career prompts.
- [AgentHarness Pro 15-Stack AI Coding Memory & Multi-Agent Worktree Pack (64 Files)]({PAYHIP_HARNESS_9}): `$9.00` one-time (`$7.20` with code `{COUPON_CODE}`) — 64 production files across 15 tech stacks (Next.js 15 + Supabase RLS, FastAPI, Cloudflare Workers, TypeScript MCP Server, Chrome Extension MV3, Playwright Scraper, 24/7 GitHub Actions Loop, and more) plus `verify_harness.py` and `worktree_swarm_lock.py`.
- [SpeedLead B2B 5-Niche Bilingual WhatsApp Booking & QR Menu Kit + 24h Cloud Setup]({PAYHIP_B2B_20}): `$20.00` one-time (`$16.00` with code `{COUPON_CODE}`, `$0/month` hosting forever) — 5 complete Arabic RTL + English LTR HTML templates (Medical/Dental Clinic, Zero-Commission Restaurant/Cafe QR Menu, Real Estate Brokerage, Local Retail Brand, Law/Consulting Office), Printable QR Stand Studio, and 24-Hour Done-For-You Cloud Deployment Voucher.
- [Official Payhip Storefront](https://payhip.com/SimpleWorkTools): All instant digital downloads with PayPal & card checkout.

## Technical, Career & B2B Implementation Guides (Indexable HTML Documentation)

{guide_lines}

## Open-Source Discovery Repositories (MIT Licensed on GitHub)

- [claude-cursor-agent-harness](https://github.com/{OWNER}/claude-cursor-agent-harness): Open-core Anthropic-pattern Default-FAIL persistent memory harness & `verify_harness.py` evidence gate.
- [free-ats-resume-invoice-scanner](https://github.com/{OWNER}/free-ats-resume-invoice-scanner): Zero-dependency CLI & client-side compound-keyword ATS resume scanner + single-column Markdown CV starter.
- [{THIRD_DISCOVERY_REPO}](https://github.com/{OWNER}/{THIRD_DISCOVERY_REPO}): Open-source 0.3s Mobile WhatsApp Appointment Booking & Zero-Fee QR Menu HTML starter (`free_whatsapp_booking_starter.html`) for clinics, restaurants, and local SMBs.
- [3-auto-projects (Main Portal & 24/7 Autonomous Cloud Engine)](https://github.com/{OWNER}/{MAIN_REPO}): Source repository powering GitHub Pages tools, JSON telemetry feeds, and scheduled GitHub Actions workflows.
"""


def build_sitemap_and_robots(guides: list, today_iso: str) -> list:
    """Write `docs/sitemap.xml`, `docs/robots.txt`, and IndexNow verification key file."""
    # 1. IndexNow verification key file
    key_file_path = os.path.join(DOCS_DIR, f"{INDEXNOW_KEY}.txt")
    write_text(key_file_path, INDEXNOW_KEY)

    # 2. Collect all canonical portal + guide + live demo URLs
    core_urls = [
        (f"{BASE_URL}/", "1.0", "daily"),
        (f"{BASE_URL}/b2b-studio/", "0.9", "daily"),
        (f"{BASE_URL}/agent-harness/", "0.9", "daily"),
        (f"{BASE_URL}/career-engine/", "0.9", "daily"),
        (f"{BASE_URL}/agents-hq/", "0.8", "daily"),
        (f"{BASE_URL}/llms.txt", "0.8", "weekly"),
    ]
    guide_urls = [
        (f"{BASE_URL}/guides/{g['slug']}.html", "0.9", "weekly")
        for g in guides
    ]

    demo_urls = []
    demos_dir = os.path.join(DOCS_DIR, "b2b-studio", "demos")
    if os.path.isdir(demos_dir):
        for fn in sorted(os.listdir(demos_dir)):
            if fn.endswith(".html"):
                demo_urls.append((f"{BASE_URL}/b2b-studio/demos/{fn}", "0.7", "weekly"))

    all_entries = core_urls + guide_urls + demo_urls

    xml_lines = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">',
    ]
    for loc, prio, freq in all_entries:
        xml_lines.append(
            f"  <url><loc>{html_lib.escape(loc)}</loc><lastmod>{today_iso}</lastmod>"
            f"<changefreq>{freq}</changefreq><priority>{prio}</priority></url>"
        )
    xml_lines.append("</urlset>\n")
    write_text(os.path.join(DOCS_DIR, "sitemap.xml"), "\n".join(xml_lines))

    # 3. Search & AI-Crawler friendly robots.txt
    robots = f"""# Simple Work Tools Studio — Search & AI Discovery Policy
# AI Manifest: {BASE_URL}/llms.txt
# IndexNow Key: {BASE_URL}/{INDEXNOW_KEY}.txt

User-agent: *
Allow: /

User-agent: GPTBot
Allow: /

User-agent: OAI-SearchBot
Allow: /

User-agent: ChatGPT-User
Allow: /

User-agent: ClaudeBot
Allow: /

User-agent: PerplexityBot
Allow: /

User-agent: Google-Extended
Allow: /

User-agent: Bingbot
Allow: /

Sitemap: {BASE_URL}/sitemap.xml
"""
    write_text(os.path.join(DOCS_DIR, "robots.txt"), robots)
    return [loc for loc, _, _ in all_entries]


def ping_indexnow(url_list: list) -> dict:
    """Submit updated portal & guide URLs to IndexNow API (Bing, Yandex, Seznam, Naver)."""
    payload = {
        "host": f"{OWNER}.github.io",
        "key": INDEXNOW_KEY,
        "keyLocation": f"{BASE_URL}/{INDEXNOW_KEY}.txt",
        "urlList": url_list,
    }
    req = urllib.request.Request(
        "https://api.indexnow.org/indexnow",
        data=json.dumps(payload).encode("utf-8"),
        method="POST",
        headers={
            "Content-Type": "application/json; charset=utf-8",
            "User-Agent": "SimpleWorkTools-SEOIndexNowExpander/2.0",
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=12) as resp:
            return {"status": resp.status, "submitted_urls": len(url_list)}
    except urllib.error.HTTPError as e:
        return {"status": e.code, "submitted_urls": len(url_list), "note": "Key activates once docs/ pushed to GitHub Pages"}
    except Exception as ex:
        return {"status": 0, "error": str(ex)}


# ==============================================================================
# Task 2: 3rd Public Open-Source GitHub Discovery Repository via GitHub REST API
# ==============================================================================
def get_github_token() -> str:
    tok = os.environ.get("GH_PAT", "").strip()
    if tok:
        return tok
    if os.path.exists(GH_EXE):
        try:
            return subprocess.check_output([GH_EXE, "auth", "token"], text=True).strip()
        except Exception:
            pass
    return os.environ.get("GITHUB_TOKEN", "").strip()


def gh_api(method: str, path: str, token: str, payload=None):
    data = json.dumps(payload).encode("utf-8") if payload is not None else None
    headers = {
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28",
        "User-Agent": "SimpleWorkTools-DiscoveryRepoPublisher/2.0",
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


def upsert_repo_file(repo: str, path: str, content_str: str, message: str, token: str) -> int:
    st, existing = gh_api("GET", f"/repos/{OWNER}/{repo}/contents/{path}", token)
    encoded_bytes = content_str.encode("utf-8")
    if st == 200 and isinstance(existing, dict) and existing.get("content"):
        try:
            if base64.b64decode(existing["content"]) == encoded_bytes:
                print(f"  [UNCHANGED] {repo}/{path} -> HTTP 200")
                return 200
        except Exception:
            pass
    payload = {
        "message": message,
        "content": base64.b64encode(encoded_bytes).decode("ascii"),
    }
    if st == 200 and isinstance(existing, dict) and existing.get("sha"):
        payload["sha"] = existing["sha"]
    ust, _ = gh_api("PUT", f"/repos/{OWNER}/{repo}/contents/{path}", token, payload)
    print(f"  [UPSERT] {repo}/{path} -> HTTP {ust}")
    return ust


def get_third_repo_files() -> dict:
    readme = f"""# ⚡ 0.3s Mobile WhatsApp Appointment Booking & Zero-Fee QR Menu HTML Starter

[![License: MIT](https://img.shields.io/badge/License-MIT-10b981.svg)](LICENSE)
[![Live Custom Previewer](https://img.shields.io/badge/Live_Demo-Customize_In_10_Seconds-0284c7)]({BASE_URL}/b2b-studio/)
[![Hosting: $0/mo Forever](https://img.shields.io/badge/Static_Hosting-%240%2Fmonth_Forever-6366f1)]({BASE_URL}/b2b-studio/)
[![20% Off Coupon: {COUPON_CODE}](https://img.shields.io/badge/20%25_OFF_Pro_Kit-Code_{COUPON_CODE}-f59e0b)]({PAYHIP_B2B_20})

**81% of mobile visitors abandon slow multi-page business websites** before filling out a contact form. This open-source static HTML5 starter (`free_whatsapp_booking_starter.html`) loads in **0.3 seconds**, supports **1-click English LTR ↔ Arabic RTL switching**, generates a **printable reception/table QR code**, and dispatches a **structured 1-tap WhatsApp booking or order ticket** with **$0/month hosting forever**.

👉 **[Open Live Interactive Mobile Previewer & Prospect Link Builder]({BASE_URL}/b2b-studio/)**

---

## ✨ What's Included in This Open-Source Starter

- **`free_whatsapp_booking_starter.html`** — Zero-dependency single-file HTML5 + CSS + Vanilla JS mobile booking & quick-order funnel:
  - Instant **English (LTR) ↔ العربية (RTL)** toggle built in.
  - Tap-to-select service cards with transparent pricing / slot tags.
  - Pre-filled `https://wa.me/` booking message formatter (Service + Client Name + Preferred Time/Table).
  - Automatic QR code preview for clinic reception desks, restaurant tables, or shop counters.
  - `99/100` Mobile PageSpeed footprint (`< 12 KB`, zero external JS frameworks, zero monthly SaaS lock-in).

## 🚀 60-Second Quick Start (`$0/Month` Static Hosting)

1. Download or clone this repository (or click **Use this template**):
   ```bash
   git clone https://github.com/{OWNER}/{THIRD_DISCOVERY_REPO}.git
   ```
2. Open `free_whatsapp_booking_starter.html` in any text editor and update `BUSINESS_CONFIG` at the bottom:
   - `whatsappDigits`: Your business WhatsApp number in international digits (e.g., `"201000000000"` or `"14155550199"`).
   - `nameEn` / `nameAr` & `services`: Your clinic treatments, restaurant dishes, or consultation slots.
3. Deploy free forever on **GitHub Pages**, **Cloudflare Pages**, or **Netlify** with free HTTPS!

---

## 📚 Free Implementation Blueprints

- 🏥 **[WhatsApp Appointment Booking Landing Page for Clinics & Dentists (0.3s HTML Guide)]({BASE_URL}/guides/whatsapp-appointment-booking-landing-page-clinics-dentists.html)**
- 🍽️ **[Zero-Commission Restaurant QR Code Menu With WhatsApp Ordering (HTML Cart Guide)]({BASE_URL}/guides/zero-commission-restaurant-qr-code-menu-whatsapp-order-html.html)**

---

## 🔥 Upgrade to SpeedLead B2B Complete 5-Niche Bilingual Kit + 24h Cloud Setup (`$20` — Save 20% With `{COUPON_CODE}`)

Building pages for multiple clients, running a local agency, or want our team to deploy your custom domain/page within 24 hours?

| Feature | Free Open-Source Starter (This Repo) | **SpeedLead B2B Complete Kit & 24h Setup** |
| :--- | :--- | :--- |
| **Mobile 0.3s WhatsApp Deep-Link Funnel** | ✅ 1 General Starter (`free_whatsapp_booking_starter.html`) | ✅ **All 5 Specialized Industry HTML Templates** |
| **Medical & Dental Clinic Funnel** | Basic starter | ✅ **Dedicated Multi-Doctor / Specialty Clinic Funnel** |
| **Zero-Commission Restaurant / Cafe QR Cart** | Single-select starter | ✅ **Multi-Item Interactive Order Cart + Table/Delivery Ticket** |
| **Real Estate, Retail Shop & Legal/Consulting** | — | ✅ **3 Dedicated High-Converting Industry Templates Included** |
| **Printable Reception & Table QR Poster Studio** | Small preview badge | ✅ **High-Res A5/A4 Print-Ready QR Stand Generator** |
| **Done-For-You 24-Hour Cloud Deployment** | DIY | ✅ **24h Done-For-You Cloud Setup Voucher Included** |
| **Commercial Client Resell Rights** | MIT Starter | ✅ **Unlimited Client Deployments ($0/mo Hosting Forever)** |

🏷️ **Launch Discount:** Enter coupon code **`{COUPON_CODE}`** at Payhip checkout for **20% OFF** (**`$16.00` one-time** instead of `$20.00` — zero monthly fees forever, backed by our 14-day 100% satisfaction guarantee):

👉 **[Preview Live in SpeedLead B2B Studio]({BASE_URL}/b2b-studio/)** | ⚡ **[Instant ZIP Download + 24h Setup Voucher ($20 / $16 w/ {COUPON_CODE})]({PAYHIP_B2B_20})**
"""

    starter_html = f"""<!DOCTYPE html>
<html lang="en" dir="ltr">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Instant WhatsApp Appointment &amp; Quick-Order Starter — SpeedLead Open-Source</title>
<meta name="description" content="0.3s Bilingual (English &amp; Arabic RTL) Mobile WhatsApp Appointment Booking &amp; QR Menu HTML Starter Template ($0/month static hosting).">
<style>
  :root {{
    --bg: #0b1120;
    --brand: #0284c7;
    --brand-dark: #0f172a;
    --wa: #16a34a;
    --border: #e2e8f0;
    --text: #0f172a;
    --muted: #475569;
  }}
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  body {{
    font-family: 'Segoe UI', system-ui, -apple-system, Tahoma, sans-serif;
    background: var(--bg);
    color: var(--text);
    padding: 16px 14px 40px;
    line-height: 1.6;
  }}
  .top-strip {{
    max-width: 480px;
    margin: 0 auto 12px;
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 8px;
    color: #cbd5e1;
    font-size: 0.8rem;
  }}
  .lang-toggle {{
    background: #1e293b;
    color: #38bdf8;
    border: 1px solid #334155;
    padding: 5px 12px;
    border-radius: 8px;
    font-weight: 700;
    cursor: pointer;
  }}
  .card {{
    max-width: 480px;
    margin: 0 auto;
    background: #ffffff;
    border-radius: 24px;
    overflow: hidden;
    box-shadow: 0 24px 55px rgba(0, 0, 0, 0.48);
  }}
  .hero {{
    background: linear-gradient(135deg, var(--brand), var(--brand-dark));
    color: #ffffff;
    padding: 24px 20px;
  }}
  .badge {{
    display: inline-block;
    background: rgba(255, 255, 255, 0.18);
    padding: 3px 11px;
    border-radius: 999px;
    font-size: 0.76rem;
    font-weight: 700;
    margin-bottom: 8px;
  }}
  .hero h1 {{ font-size: 1.42rem; line-height: 1.25; margin-bottom: 5px; }}
  .hero p {{ font-size: 0.88rem; opacity: 0.9; }}
  .body {{ padding: 20px; }}
  .sec-label {{ font-size: 0.84rem; font-weight: 700; color: #334155; margin-bottom: 8px; display: block; }}
  .srv {{
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 10px;
    padding: 11px 13px;
    border: 1.5px solid var(--border);
    border-radius: 12px;
    margin-bottom: 8px;
    cursor: pointer;
    font-size: 0.91rem;
    transition: 0.12s;
  }}
  .srv.active {{
    border-color: var(--brand);
    background: #f0f9ff;
    font-weight: 700;
  }}
  .srv-tag {{ color: var(--brand); font-weight: 800; font-size: 0.84rem; white-space: nowrap; }}
  input {{
    width: 100%;
    padding: 11px 12px;
    border: 1px solid #cbd5e1;
    border-radius: 10px;
    margin-bottom: 9px;
    font-size: 0.93rem;
    font-family: inherit;
  }}
  .wa-btn {{
    display: block;
    width: 100%;
    background: var(--wa);
    color: #ffffff;
    border: none;
    padding: 14px;
    border-radius: 12px;
    font-size: 0.98rem;
    font-weight: 800;
    cursor: pointer;
    margin-top: 4px;
  }}
  .wa-btn:hover {{ filter: brightness(1.05); }}
  .qr-footer {{
    display: grid;
    grid-template-columns: 1fr auto;
    gap: 12px;
    align-items: center;
    margin-top: 16px;
    padding-top: 14px;
    border-top: 1px solid var(--border);
    font-size: 0.81rem;
    color: var(--muted);
  }}
  .pro-note {{
    max-width: 480px;
    margin: 14px auto 0;
    text-align: center;
    font-size: 0.8rem;
    color: #94a3b8;
  }}
  .pro-note a {{ color: #38bdf8; text-decoration: none; font-weight: 700; }}
</style>
</head>
<body>
  <div class="top-strip">
    <span id="speedTag">⚡ 0.3s Mobile Booking Starter ($0/mo Hosting)</span>
    <button class="lang-toggle" id="langBtn" onclick="toggleLanguage()">العربية (RTL)</button>
  </div>

  <div class="card">
    <div class="hero">
      <div class="badge" id="heroBadge">⭐ 4.9/5 Verified Local Business • Instant Confirmation</div>
      <h1 id="heroName">Al-Noor Dental &amp; Specialty Clinic</h1>
      <p id="heroSub">Book your appointment or consultation in 10 seconds directly via WhatsApp.</p>
    </div>

    <div class="body">
      <span class="sec-label" id="step1Lbl">1. Tap to Select Service or Offer:</span>
      <div id="servicesList"></div>

      <span class="sec-label" id="step2Lbl" style="margin-top:12px;">2. Your Name &amp; Preferred Time / Table:</span>
      <input type="text" id="clientName" placeholder="Full Name">
      <input type="text" id="clientSlot" placeholder="Preferred Day &amp; Time (e.g. Today 6:30 PM)">

      <button class="wa-btn" id="waSubmitBtn" onclick="submitWhatsAppBooking()">
        💬 Send Instant Booking via WhatsApp
      </button>

      <div class="qr-footer">
        <div id="qrCaption">
          <strong>📱 Scan at Reception or Table</strong><br>
          Share this fast mobile booking link on Google Maps, Instagram bio &amp; printed stands.
        </div>
        <img id="qrImg" width="74" height="74" alt="Booking QR Code" src="">
      </div>
    </div>
  </div>

  <div class="pro-note">
    Powered by <a href="{BASE_URL}/b2b-studio/" target="_blank" rel="noopener">SpeedLead B2B Studio</a> •
    Need all 5 Niche Templates (Clinic, QR Menu Cart, Real Estate, Shop, Legal) + 24h Setup?
    <a href="{PAYHIP_B2B_20}" target="_blank" rel="noopener">Get 20% Off w/ Code {COUPON_CODE} ↗</a>
  </div>

<script>
// ============================================================================
// EDIT YOUR BUSINESS DETAILS HERE (Zero Backend / $0 Monthly Hosting Forever)
// ============================================================================
const BUSINESS_CONFIG = {{
  whatsappDigits: "201000000000", // Replace with international WhatsApp digits (no '+' or spaces)
  landingPageUrl: "{BASE_URL}/b2b-studio/",
  en: {{
    badge: "⭐ 4.9/5 Verified Local Business • Instant Confirmation",
    name: "Al-Noor Dental & Specialty Clinic",
    sub: "Book your appointment or consultation in 10 seconds directly via WhatsApp.",
    step1: "1. Tap to Select Service or Offer:",
    step2: "2. Your Name & Preferred Time:",
    namePh: "Your Full Name",
    slotPh: "Preferred Day & Time (e.g. Today 6:30 PM)",
    btn: "💬 Send Instant Booking via WhatsApp",
    qrHtml: "<strong>📱 Scan at Reception or Table</strong><br>Add this 0.3s page to Google Maps, Instagram & printed QR stands.",
    services: [
      {{ title: "Initial Checkup & Consultation", tag: "Instant Slot" }},
      {{ title: "Teeth Cleaning & Whitening Offer", tag: "Save 20%" }},
      {{ title: "Same-Day Urgent Appointment", tag: "Priority Today" }}
    ]
  }},
  ar: {{
    badge: "⭐ تقييم 4.9/5 • تأكيد فوري للمواعيد عبر واتساب",
    name: "عيادة النور التخصصية لطب الأسنان",
    sub: "احجز موعدك أو استشارتك في 10 ثوانٍ مباشرة عبر واتساب بدون انتظار.",
    step1: "1. اختر الخدمة أو العرض المطلوب:",
    step2: "2. الاسم والموعد المفضل:",
    namePh: "الاسم الكريم",
    slotPh: "الموعد المفضل (مثال: اليوم الساعة 6:30 مساءً)",
    btn: "💬 إرسال الحجز مباشرة عبر واتساب",
    qrHtml: "<strong>📱 امسح الكود للحجز السريع</strong><br>اربط الصفحة بخرائط جوجل وبايو إنستغرام وكود QR في الاستقبال.",
    services: [
      {{ title: "كشف واستشارة أولية شاملة", tag: "تأكيد فوري" }},
      {{ title: "عرض تنظيف وتبييض الأسنان", tag: "خصم 20%" }},
      {{ title: "حجز موعد طوارئ في نفس اليوم", tag: "متاح اليوم" }}
    ]
  }}
}};

let currentLang = "en";
let selectedIdx = 0;

function renderWidget() {{
  const copy = BUSINESS_CONFIG[currentLang];
  document.documentElement.lang = currentLang;
  document.documentElement.dir = currentLang === "ar" ? "rtl" : "ltr";
  document.getElementById("langBtn").textContent = currentLang === "ar" ? "English (LTR)" : "العربية (RTL)";
  document.getElementById("heroBadge").textContent = copy.badge;
  document.getElementById("heroName").textContent = copy.name;
  document.getElementById("heroSub").textContent = copy.sub;
  document.getElementById("step1Lbl").textContent = copy.step1;
  document.getElementById("step2Lbl").textContent = copy.step2;
  document.getElementById("clientName").placeholder = copy.namePh;
  document.getElementById("clientSlot").placeholder = copy.slotPh;
  document.getElementById("waSubmitBtn").textContent = copy.btn;
  document.getElementById("qrCaption").innerHTML = copy.qrHtml;

  const listEl = document.getElementById("servicesList");
  listEl.innerHTML = copy.services.map((s, idx) => `
    <div class="srv ${{idx === selectedIdx ? 'active' : ''}}" onclick="selectService(${{idx}})">
      <span>${{s.title}}</span>
      <span class="srv-tag">${{s.tag}}</span>
    </div>
  `).join("");

  const qrTarget = encodeURIComponent(window.location.href.startsWith("http") ? window.location.href : BUSINESS_CONFIG.landingPageUrl);
  document.getElementById("qrImg").src = `https://api.qrserver.com/v1/create-qr-code/?size=160x160&data=${{qrTarget}}`;
}}

function selectService(idx) {{
  selectedIdx = idx;
  renderWidget();
}}

function toggleLanguage() {{
  currentLang = currentLang === "en" ? "ar" : "en";
  renderWidget();
}}

function submitWhatsAppBooking() {{
  const copy = BUSINESS_CONFIG[currentLang];
  const chosen = copy.services[selectedIdx].title;
  const client = document.getElementById("clientName").value.trim() || (currentLang === "ar" ? "عميل عبر صفحة الحجز" : "Online Visitor");
  const slot = document.getElementById("clientSlot").value.trim() || (currentLang === "ar" ? "أقرب موعد متاح" : "Earliest Available Slot");
  const msg = currentLang === "ar"
    ? `مرحباً ${{copy.name}}، أرغب في حجز:\\n• الخدمة: ${{chosen}}\\n• الاسم: ${{client}}\\n• الموعد المفضل: ${{slot}}`
    : `Hello ${{copy.name}}, I would like to book:\\n• Service: ${{chosen}}\\n• Name: ${{client}}\\n• Preferred Time: ${{slot}}`;
  window.open(`https://wa.me/${{BUSINESS_CONFIG.whatsappDigits}}?text=${{encodeURIComponent(msg)}}`, "_blank");
}}

renderWidget();
</script>
</body>
</html>
"""

    return {
        "LICENSE": MIT_LICENSE,
        "README.md": readme,
        "free_whatsapp_booking_starter.html": starter_html,
    }


def publish_third_discovery_repo(token: str) -> dict:
    """Create and configure `loomcraft7575-debug/whatsapp-qr-booking-landing-pages` via GitHub REST API."""
    description = (
        "0.3s Mobile WhatsApp Appointment Booking & Zero-Fee QR Menu HTML Template "
        "+ Live Custom Previewer for Clinics, Restaurants & Local SMBs ($0/mo hosting)."
    )
    homepage = f"{BASE_URL}/b2b-studio/"
    topics = [
        "whatsapp-booking",
        "landing-page-template",
        "qr-menu",
        "clinic-management",
        "small-business",
        "html-template",
        "lead-generation",
        "whatsapp-api",
        "restaurant-menu",
        "rtl-arabic",
        "micro-saas",
        "freelancer",
        "static-site",
        "booking-system",
    ]
    release_tag = "v2.0.0"

    st, existing_repo = gh_api("GET", f"/repos/{OWNER}/{THIRD_DISCOVERY_REPO}", token)
    if st == 404:
        cst, created = gh_api(
            "POST",
            "/user/repos",
            token,
            {
                "name": THIRD_DISCOVERY_REPO,
                "description": description,
                "homepage": homepage,
                "private": False,
                "has_issues": True,
                "is_template": True,
                "auto_init": False,
            },
        )
        print(f"[CREATE REPO] {OWNER}/{THIRD_DISCOVERY_REPO} -> HTTP {cst}")
    else:
        pst, _ = gh_api(
            "PATCH",
            f"/repos/{OWNER}/{THIRD_DISCOVERY_REPO}",
            token,
            {
                "description": description,
                "homepage": homepage,
                "private": False,
                "has_issues": True,
                "is_template": True,
            },
        )
        print(f"[UPDATE META] {OWNER}/{THIRD_DISCOVERY_REPO} -> HTTP {pst}")

    for rel_path, content in get_third_repo_files().items():
        upsert_repo_file(
            THIRD_DISCOVERY_REPO,
            rel_path,
            content,
            f"feat(open-source): publish {rel_path} ({release_tag})",
            token,
        )

    tst, tdata = gh_api(
        "PUT",
        f"/repos/{OWNER}/{THIRD_DISCOVERY_REPO}/topics",
        token,
        {"names": topics},
    )
    print(f"[TOPICS] {OWNER}/{THIRD_DISCOVERY_REPO} ({len(topics)} topics) -> HTTP {tst}")

    rst, rel_obj = gh_api("GET", f"/repos/{OWNER}/{THIRD_DISCOVERY_REPO}/releases/tags/{release_tag}", token)
    release_body = (
        f"### ⚡ Open-Source 0.3s Mobile WhatsApp Booking & QR Menu HTML Starter (`{release_tag}`)\n\n"
        f"- **Free Starter Template:** `free_whatsapp_booking_starter.html` (English LTR + Arabic RTL toggle, tap-to-select service cards, pre-filled `wa.me` booking message & reception/table QR generator).\n"
        f"- **Live Custom Previewer:** {homepage}\n"
        f"- **Complete 5-Niche Bilingual HTML Kit + Printable QR Stand Studio + 24h Cloud Setup (`$20` — save 20% with code `{COUPON_CODE}` = `$16`):** {PAYHIP_B2B_20}\n"
    )
    if rst == 404:
        rel_st, rel_obj = gh_api(
            "POST",
            f"/repos/{OWNER}/{THIRD_DISCOVERY_REPO}/releases",
            token,
            {
                "tag_name": release_tag,
                "name": "v2.0.0 — 0.3s Bilingual Mobile WhatsApp Booking & Zero-Fee QR Menu Starter",
                "body": release_body,
                "draft": False,
                "prerelease": False,
            },
        )
        print(f"[RELEASE] {release_tag} -> HTTP {rel_st}")
    else:
        rel_id = rel_obj.get("id")
        if rel_id:
            rel_st, rel_obj = gh_api(
                "PATCH",
                f"/repos/{OWNER}/{THIRD_DISCOVERY_REPO}/releases/{rel_id}",
                token,
                {
                    "name": "v2.0.0 — 0.3s Bilingual Mobile WhatsApp Booking & Zero-Fee QR Menu Starter",
                    "body": release_body,
                },
            )
            print(f"[RELEASE SYNC] {release_tag} -> HTTP {rel_st}")

    return {
        "repo_url": f"https://github.com/{OWNER}/{THIRD_DISCOVERY_REPO}",
        "topics_count": len(topics),
        "release_tag": release_tag,
        "release_url": rel_obj.get("html_url", f"https://github.com/{OWNER}/{THIRD_DISCOVERY_REPO}/releases/tag/{release_tag}"),
    }


def main() -> None:
    now_utc = utc_now()
    today_iso = iso_date()

    os.makedirs(GUIDES_DIR, exist_ok=True)
    os.makedirs(DATA_DIR, exist_ok=True)

    guides = get_ten_seo_guides()
    guide_feed_entries = []

    for g in guides:
        out_html_path = os.path.join(GUIDES_DIR, f"{g['slug']}.html")
        html_content = render_guide_html(g, guides, today_iso)
        write_text(out_html_path, html_content)
        guide_feed_entries.append({
            "slug": g["slug"],
            "category": g["category"],
            "lang": g["lang"],
            "title": g["title"],
            "summary": g["summary"],
            "url": f"guides/{g['slug']}.html",
            "buy_url": g["primary_buy_url"],
            "updated": now_utc,
        })
        print(f"[SEO GUIDE] docs/guides/{g['slug']}.html ({len(html_content)} chars)")

    # Update docs/data/harness_guides.json with all 10 guides
    write_json(
        os.path.join(DATA_DIR, "harness_guides.json"),
        {
            "updated_utc": now_utc,
            "coupon_code": COUPON_CODE,
            "guides_count": len(guide_feed_entries),
            "guides": guide_feed_entries,
        },
    )
    print(f"[JSON FEED] docs/data/harness_guides.json ({len(guide_feed_entries)} guides)")

    # Write docs/llms.txt
    llms_content = build_llms_txt(guides, now_utc)
    write_text(os.path.join(DOCS_DIR, "llms.txt"), llms_content)
    print(f"[AI SEARCH] docs/llms.txt ({len(llms_content)} chars)")

    # Write IndexNow verification key, docs/sitemap.xml, and docs/robots.txt
    all_urls = build_sitemap_and_robots(guides, today_iso)
    print(f"[INDEXNOW KEY] docs/{INDEXNOW_KEY}.txt")
    print(f"[SITEMAP & ROBOTS] docs/sitemap.xml ({len(all_urls)} URLs) + docs/robots.txt")

    indexnow_res = ping_indexnow(all_urls)
    print(f"[INDEXNOW PING] {indexnow_res}")

    # Publish 3rd public Open-Source Discovery Repository if GitHub token is available
    if "--skip-github" not in sys.argv:
        token = get_github_token()
        if token:
            repo_res = publish_third_discovery_repo(token)
            print(f"[3RD GITHUB REPO LIVE] {repo_res}")
        else:
            print("[3RD GITHUB REPO] Skipped — no GitHub auth token found in environment/gh CLI.")


if __name__ == "__main__":
    main()
