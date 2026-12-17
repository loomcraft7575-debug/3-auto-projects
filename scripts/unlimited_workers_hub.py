#!/usr/bin/env python3
"""
Manager -> Zero-Credit Auto-Rotating AI Workers Dispatcher (`unlimited_workers_hub.py` v2.0)
Designed so Antigravity (the Manager / المدير) spends <5% of its 5-hour quota while delegating
heavy Arabic copywriting, YouTube scripting, 10-language dubbing translations (0% Hebrew),
and HTML/code customization to external non-credit-depleting 2026 AI models:

Hardware-Matched & Zero-Credit Rotation Queue:
  1. `Google Colab / Kaggle GPU Tunnel` (24GB L4 -> `qwen3:30b-a3b` / `qwen3-coder:30b` / `fanar2:27b`;
     15GB Free T4 -> `gemma4:12b` / `qwen3:14b` / `qwen3-coder:14b` — 0 Compute Units burned on T4!).
  2. `Google AI Studio Free Tier` (`gemini-2.5-flash` — $0 free tier, resets every 24h forever, no credit wallet).
  3. `OpenRouter Free Router` (`openrouter/free` -> auto-routes across `:free` builds of `Qwen3`, `DeepSeek-R1`, `Gemma`).
  4. `Cloudflare Workers AI Free` (`@cf/qwen/qwen2.5-coder-32b-instruct` / Llama — daily free reset, $0).
  5. `GitHub Models Cloud` (`gpt-4o-mini` via `GITHUB_TOKEN` — free 24/7 cloud fallback).

Every worker automatically receives `AGENTS_BRAIN.md` as its System Prompt before executing any task.
"""
import argparse
import json
import os
import subprocess
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BRAIN_PATH = os.path.join(ROOT, "AGENTS_BRAIN.md")
CONFIG_PATH = os.path.join(ROOT, "agents_hq", "state", "worker_endpoints.json")


def load_brain():
    if os.path.exists(BRAIN_PATH):
        with open(BRAIN_PATH, "r", encoding="utf-8") as f:
            return f.read()
    return "You are an execution worker for Paper & Systems / Simple Work Tools."


def load_config():
    cfg = {}
    if os.path.exists(CONFIG_PATH):
        try:
            with open(CONFIG_PATH, "r", encoding="utf-8") as f:
                cfg = json.load(f)
        except Exception:
            cfg = {}
    return {
        "colab_gpu_url": os.environ.get("QWEN_COLAB_URL", cfg.get("qwen_colab_url", "")).strip().rstrip("/"),
        "colab_model_coding": cfg.get("colab_model_coding", "swt-qwen3-coder"),
        "colab_model_arabic": cfg.get("colab_model_arabic", "swt-qwen3-arabic"),
        "ai_studio_free_key": os.environ.get("GEMINI_FREE_KEY", cfg.get("gemini_api_key", "")).strip(),
        "openrouter_free_key": os.environ.get("OPENROUTER_API_KEY", cfg.get("openrouter_free_key", "")).strip(),
        "cf_account_id": os.environ.get("CF_ACCOUNT_ID", cfg.get("cf_account_id", "")).strip(),
        "cf_api_token": os.environ.get("CF_API_TOKEN", cfg.get("cf_api_token", "")).strip(),
        "github_token": os.environ.get("GITHUB_TOKEN", "").strip(),
    }


def get_gh_cli_token():
    for candidate in [
        "gh",
        r"C:\Users\Ahmed\AppData\Local\Microsoft\WinGet\Packages\GitHub.cli_Microsoft.Winget.Source_8wekyb3d8bbwe\bin\gh.exe",
    ]:
        try:
            tok = subprocess.check_output([candidate, "auth", "token"], text=True, stderr=subprocess.DEVNULL).strip()
            if tok:
                return tok
        except Exception:
            pass
    return ""


def call_openai_endpoint(url, api_key, model, sys_prompt, task, extra_headers=None, timeout=120):
    headers = {"Content-Type": "application/json", "User-Agent": "PaperAndSystems-Workers/2.0"}
    if api_key:
        headers["Authorization"] = f"Bearer {api_key}"
    if extra_headers:
        headers.update(extra_headers)
    body = json.dumps({
        "model": model,
        "temperature": 0.35,
        "messages": [
            {"role": "system", "content": sys_prompt},
            {"role": "user", "content": task},
        ],
    }).encode("utf-8")
    req = urllib.request.Request(url, data=body, headers=headers, method="POST")
    with urllib.request.urlopen(req, timeout=timeout) as r:
        data = json.loads(r.read().decode("utf-8"))
        return data["choices"][0]["message"]["content"]


def call_ai_studio_free(api_key, sys_prompt, task):
    url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent?key={api_key}"
    body = json.dumps({
        "systemInstruction": {"parts": [{"text": sys_prompt}]},
        "contents": [{"role": "user", "parts": [{"text": task}]}],
        "generationConfig": {"temperature": 0.35},
    }).encode("utf-8")
    req = urllib.request.Request(url, data=body, headers={"Content-Type": "application/json"}, method="POST")
    with urllib.request.urlopen(req, timeout=120) as r:
        data = json.loads(r.read().decode("utf-8"))
        return data["candidates"][0]["content"]["parts"][0]["text"]


def call_cloudflare_free(account_id, api_token, sys_prompt, task):
    url = f"https://api.cloudflare.com/client/v4/accounts/{account_id}/ai/v1/chat/completions"
    return call_openai_endpoint(url, api_token, "@cf/qwen/qwen2.5-coder-32b-instruct", sys_prompt, task)


def dispatch_task(task_prompt, role="arabic"):
    brain = load_brain()
    cfg = load_config()
    errors = []

    # 1. Self-Hosted GPU Server (Colab Free T4 15GB / L4 24GB / Kaggle Dual-T4 30GB) — Zero API Caps
    if cfg["colab_gpu_url"]:
        target_model = cfg["colab_model_coding"] if role == "code" else cfg["colab_model_arabic"]
        try:
            out = call_openai_endpoint(f"{cfg['colab_gpu_url']}/v1/chat/completions", "", target_model, brain, task_prompt)
            return {"ok": True, "worker": f"Colab-GPU:{target_model}", "credits_used": 0, "output": out}
        except Exception as e:
            errors.append(f"Colab-GPU: {e}")

    # 2. Google AI Studio Free Tier (Daily Reset Forever, $0 No Credit Wallet)
    if cfg["ai_studio_free_key"]:
        try:
            out = call_ai_studio_free(cfg["ai_studio_free_key"], brain, task_prompt)
            return {"ok": True, "worker": "AIStudio-Free:gemini-2.5-flash", "credits_used": 0, "output": out}
        except Exception as e:
            errors.append(f"AIStudio-Free: {e}")

    # 3. OpenRouter `:free` Auto-Router (Qwen3 / DeepSeek-R1 / Gemma `:free` — $0)
    if cfg["openrouter_free_key"]:
        try:
            out = call_openai_endpoint(
                "https://openrouter.ai/api/v1/chat/completions",
                cfg["openrouter_free_key"],
                "openrouter/free",
                brain,
                task_prompt,
                extra_headers={"HTTP-Referer": "https://loomcraft7575-debug.github.io/3-auto-projects/"},
            )
            return {"ok": True, "worker": "OpenRouter-Free:openrouter/free", "credits_used": 0, "output": out}
        except Exception as e:
            errors.append(f"OpenRouter-Free: {e}")

    # 4. Cloudflare Workers AI Free Daily Quota ($0)
    if cfg["cf_account_id"] and cfg["cf_api_token"]:
        try:
            out = call_cloudflare_free(cfg["cf_account_id"], cfg["cf_api_token"], brain, task_prompt)
            return {"ok": True, "worker": "Cloudflare-Free:qwen-coder-32b", "credits_used": 0, "output": out}
        except Exception as e:
            errors.append(f"Cloudflare-Free: {e}")

    # 5. GitHub Models Free Cloud Fallback ($0)
    gh_tok = cfg["github_token"] or get_gh_cli_token()
    if gh_tok:
        try:
            out = call_openai_endpoint("https://models.inference.ai.azure.com/chat/completions", gh_tok, "gpt-4o-mini", brain, task_prompt)
            return {"ok": True, "worker": "GitHub-Models-Free:gpt-4o-mini", "credits_used": 0, "output": out}
        except Exception as e:
            errors.append(f"GitHub-Models: {e}")

    return {"ok": False, "errors": errors}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--task", help="Task prompt to execute on zero-credit external workers")
    ap.add_argument("--role", default="arabic", choices=["arabic", "code"])
    ap.add_argument("--set-colab-url", help="Register active Google Colab / Kaggle GPU tunnel URL")
    ap.add_argument("--set-aistudio-key", help="Register free Google AI Studio key ($0 daily reset tier)")
    ap.add_argument("--set-openrouter-key", help="Register free OpenRouter key (for openrouter/free models)")
    ap.add_argument("--out", help="Write worker output to file")
    ap.add_argument("--status", action="store_true")
    args = ap.parse_args()

    os.makedirs(os.path.dirname(CONFIG_PATH), exist_ok=True)
    raw_cfg = {}
    if os.path.exists(CONFIG_PATH):
        try:
            with open(CONFIG_PATH, "r", encoding="utf-8") as f:
                raw_cfg = json.load(f)
        except Exception:
            raw_cfg = {}

    changed = False
    if args.set_colab_url:
        raw_cfg["qwen_colab_url"] = args.set_colab_url.strip().rstrip("/")
        changed = True
    if args.set_aistudio_key:
        raw_cfg["gemini_api_key"] = args.set_aistudio_key.strip()
        changed = True
    if args.set_openrouter_key:
        raw_cfg["openrouter_free_key"] = args.set_openrouter_key.strip()
        changed = True
    if changed:
        with open(CONFIG_PATH, "w", encoding="utf-8") as f:
            json.dump(raw_cfg, f, indent=2)
        print("WORKER_CONFIG_SAVED")
        return

    if args.status or not args.task:
        cfg = load_config()
        print(json.dumps({
            "brain_injected": os.path.exists(BRAIN_PATH),
            "brain_size_chars": len(load_brain()),
            "zero_local_bandwidth_enforced": True,
            "rotation_queue": [
                {"slot": 1, "engine": "Colab/Kaggle Free GPU (Qwen3-30B-A3B / Qwen3-Coder / Gemma-4-12B)", "configured": bool(cfg["colab_gpu_url"])},
                {"slot": 2, "engine": "Google AI Studio Free Tier (Gemini 2.5 Flash — resets daily $0)", "configured": bool(cfg["ai_studio_free_key"])},
                {"slot": 3, "engine": "OpenRouter Free Auto-Router (Qwen3 / DeepSeek-R1 :free — $0)", "configured": bool(cfg["openrouter_free_key"])},
                {"slot": 4, "engine": "Cloudflare Workers AI Free Daily Tier ($0)", "configured": bool(cfg["cf_account_id"] and cfg["cf_api_token"])},
                {"slot": 5, "engine": "GitHub Models Cloud Free Tier ($0)", "configured": bool(cfg["github_token"] or get_gh_cli_token())},
            ],
        }, indent=2))
        return

    res = dispatch_task(args.task, args.role)
    if args.out and res.get("ok"):
        os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
        with open(args.out, "w", encoding="utf-8") as f:
            f.write(res["output"])
    print(json.dumps(res, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
