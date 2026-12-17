#!/usr/bin/env python3
"""
Manager -> Unlimited External AI Workers Dispatcher (`unlimited_workers_hub.py`)
Allows Antigravity (the Manager / المدير) to offload heavy coding, YouTube scripting, multi-language translation,
and B2B lead personalization to external 0-Antigravity-credit AI workers automatically pre-loaded with `AGENTS_BRAIN.md`:

Supported Worker Pools (Auto-Fallback Priority):
  1. `QWEN_COLAB_URL`   — Qwen3-Coder / Qwen3-32B running on Google's L4/T4 GPU servers via your 200 monthly Colab Compute Units (bundled in $20 Google AI Pro). Unlimited tokens!
  2. `GEMINI_API_KEY`   — Google Developer Program $10/mo free credit pool (bundled in $20 Google AI Pro -> ~66M Gemini Flash tokens/mo or Vertex AI Qwen3 MaaS).
  3. `GITHUB_TOKEN`     — Free GitHub Models API (`openai/gpt-4o-mini`) for 24/7 cloud execution.

Usage from Manager (Antigravity) or CLI:
  python scripts/unlimited_workers_hub.py --task "Write EP04 Arabic Short script + 4 non-Hebrew dubs" --out scratch/ep04_draft.json
"""
import argparse
import json
import os
import subprocess
import sys
import urllib.error
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BRAIN_PATH = os.path.join(ROOT, "AGENTS_BRAIN.md")
CONFIG_PATH = os.path.join(ROOT, "agents_hq", "state", "worker_endpoints.json")


def load_brain():
    if os.path.exists(BRAIN_PATH):
        with open(BRAIN_PATH, "r", encoding="utf-8") as f:
            return f.read()
    return "You are an execution worker for Simple Work Tools."


def load_endpoints():
    cfg = {}
    if os.path.exists(CONFIG_PATH):
        try:
            with open(CONFIG_PATH, "r", encoding="utf-8") as f:
                cfg = json.load(f)
        except Exception:
            cfg = {}
    return {
        "qwen_colab_url": os.environ.get("QWEN_COLAB_URL", cfg.get("qwen_colab_url", "")).strip().rstrip("/"),
        "qwen_model": os.environ.get("QWEN_MODEL", cfg.get("qwen_model", "qwen2.5-coder:14b")).strip(),
        "gemini_api_key": os.environ.get("GEMINI_API_KEY", cfg.get("gemini_api_key", "")).strip(),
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


def call_openai_compatible(base_url, api_key, model, system_prompt, user_task, timeout=120):
    url = f"{base_url}/chat/completions" if not base_url.endswith("/chat/completions") else base_url
    headers = {"Content-Type": "application/json", "User-Agent": "UnlimitedWorkersHub/1.0"}
    if api_key:
        headers["Authorization"] = f"Bearer {api_key}"
    payload = {
        "model": model,
        "temperature": 0.35,
        "messages": [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_task},
        ],
    }
    req = urllib.request.Request(url, data=json.dumps(payload).encode("utf-8"), headers=headers, method="POST")
    with urllib.request.urlopen(req, timeout=timeout) as r:
        raw = r.read().decode("utf-8")
        data = json.loads(raw)
        return data["choices"][0]["message"]["content"]


def call_gemini_api(api_key, system_prompt, user_task, model="gemini-2.5-flash"):
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent?key={api_key}"
    payload = {
        "systemInstruction": {"parts": [{"text": system_prompt}]},
        "contents": [{"role": "user", "parts": [{"text": user_task}]}],
        "generationConfig": {"temperature": 0.35},
    }
    req = urllib.request.Request(
        url, data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"}, method="POST"
    )
    with urllib.request.urlopen(req, timeout=120) as r:
        data = json.loads(r.read().decode("utf-8"))
        return data["candidates"][0]["content"]["parts"][0]["text"]


def dispatch_task(task_prompt, preferred_pool="auto"):
    brain = load_brain()
    ep = load_endpoints()
    errors = []

    # Pool 1: Qwen3 / Qwen-Coder on Google Colab Pro GPU Server (Unlimited tokens, 0 Antigravity quota)
    if ep["qwen_colab_url"] and preferred_pool in ("auto", "qwen"):
        try:
            ans = call_openai_compatible(ep["qwen_colab_url"] + "/v1", "", ep["qwen_model"], brain, task_prompt)
            return {"ok": True, "worker": f"Google-Colab-GPU:{ep['qwen_model']}", "output": ans}
        except Exception as e:
            errors.append(f"Qwen-Colab: {e}")

    # Pool 2: Google Developer Program $10/mo Credit / Free AI Studio Gemini Key
    if ep["gemini_api_key"] and preferred_pool in ("auto", "gemini"):
        try:
            ans = call_gemini_api(ep["gemini_api_key"], brain, task_prompt)
            return {"ok": True, "worker": "Google-AI-Pro-DevCredits:gemini-2.5-flash", "output": ans}
        except Exception as e:
            errors.append(f"Gemini-API: {e}")

    # Pool 3: GitHub Models Cloud Worker
    gh_tok = ep["github_token"] or get_gh_cli_token()
    if gh_tok and preferred_pool in ("auto", "github"):
        try:
            ans = call_openai_compatible("https://models.inference.ai.azure.com", gh_tok, "gpt-4o-mini", brain, task_prompt)
            return {"ok": True, "worker": "GitHub-Models:gpt-4o-mini", "output": ans}
        except Exception as e:
            errors.append(f"GitHub-Models: {e}")

    return {"ok": False, "errors": errors, "hint": "Connect Colab Qwen URL or Gemini API key in agents_hq/state/worker_endpoints.json"}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--task", help="Task prompt for the external worker")
    ap.add_argument("--pool", default="auto", choices=["auto", "qwen", "gemini", "github"])
    ap.add_argument("--set-qwen-url", help="Save active Google Colab Cloudflare Tunnel URL for Qwen worker")
    ap.add_argument("--set-gemini-key", help="Save Google AI Studio / Developer Program API key for external workers")
    ap.add_argument("--out", help="Optional output file path")
    ap.add_argument("--status", action="store_true", help="Print configured worker pools and brain size")
    args = ap.parse_args()

    os.makedirs(os.path.dirname(CONFIG_PATH), exist_ok=True)
    cfg = {}
    if os.path.exists(CONFIG_PATH):
        try:
            with open(CONFIG_PATH, "r", encoding="utf-8") as f:
                cfg = json.load(f)
        except Exception:
            cfg = {}

    if args.set_qwen_url:
        cfg["qwen_colab_url"] = args.set_qwen_url.strip().rstrip("/")
        with open(CONFIG_PATH, "w", encoding="utf-8") as f:
            json.dump(cfg, f, indent=2)
        print("SAVED_QWEN_COLAB_URL:", cfg["qwen_colab_url"])
        return

    if args.set_gemini_key:
        cfg["gemini_api_key"] = args.set_gemini_key.strip()
        with open(CONFIG_PATH, "w", encoding="utf-8") as f:
            json.dump(cfg, f, indent=2)
        print("SAVED_EXTERNAL_GEMINI_KEY: [masked]")
        return

    if args.status or not args.task:
        ep = load_endpoints()
        brain = load_brain()
        print(json.dumps({
            "brain_loaded": os.path.exists(BRAIN_PATH),
            "brain_chars": len(brain),
            "pool_1_qwen_google_colab_gpu": bool(ep["qwen_colab_url"]),
            "pool_2_google_dev_credits_api": bool(ep["gemini_api_key"]),
            "pool_3_github_models_cloud": bool(ep["github_token"] or get_gh_cli_token()),
        }, indent=2))
        return

    res = dispatch_task(args.task, args.pool)
    if args.out and res.get("ok"):
        os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
        with open(args.out, "w", encoding="utf-8") as f:
            f.write(res["output"])
    print(json.dumps(res, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
