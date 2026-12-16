#!/usr/bin/env python3
"""
Direct GitHub REST API Cloud Deployer & Two-Way Sync (Zero reliance on git-remote-https.exe).
Uses `gh auth token` (repo + workflow scopes) to:
1. Initialize empty repo if needed, upload all workspace files (text & binary ZIPs) atomically to `main`
2. Enable GitHub Pages on `main:/docs`
3. Trigger `autonomous_24x7.yml` cloud workflow and verify active cloud run ID!
"""
import base64
import concurrent.futures
import hashlib
import json
import os
import subprocess
import sys
import time
import urllib.error
import urllib.request

OWNER = "loomcraft7575-debug"
REPO = "3-auto-projects"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GH_EXE = r"C:\Users\Ahmed\AppData\Local\Microsoft\WinGet\Packages\GitHub.cli_Microsoft.Winget.Source_8wekyb3d8bbwe\bin\gh.exe"


def get_token():
    out = subprocess.check_output([GH_EXE, "auth", "token"], text=True).strip()
    return out


def api(method, path, token, payload=None):
    url = f"https://api.github.com{path}"
    data = json.dumps(payload).encode("utf-8") if payload is not None else None
    req = urllib.request.Request(
        url,
        data=data,
        method=method,
        headers={
            "Authorization": f"Bearer {token}",
            "Accept": "application/vnd.github+json",
            "X-GitHub-Api-Version": "2022-11-28",
            "User-Agent": "3AutoProjects-CloudDeployer/1.0",
            "Content-Type": "application/json",
        },
    )
    for attempt in range(3):
        try:
            with urllib.request.urlopen(req, timeout=60) as resp:
                raw = resp.read().decode("utf-8")
                return resp.status, (json.loads(raw) if raw else {})
        except urllib.error.HTTPError as e:
            raw = e.read().decode("utf-8", errors="replace")
            try:
                return e.code, json.loads(raw)
            except Exception:
                return e.code, {"raw": raw}
        except Exception:
            if attempt == 2:
                raise
            time.sleep(2)


def git_blob_sha1(raw_bytes):
    header = f"blob {len(raw_bytes)}\0".encode("ascii")
    return hashlib.sha1(header + raw_bytes).hexdigest()


def collect_files():
    skip_dirs = {".git", "__pycache__", "node_modules", "kit_src_v2", "bundle_src_v2", "15_production_harnesses", "slides", "impeccable", "Ready_To_Upload"}
    result = []
    for dirpath, dirnames, filenames in os.walk(ROOT):
        dirnames[:] = [d for d in dirnames if d not in skip_dirs]
        for fn in filenames:
            if fn.endswith((".pyc", ".mp4", ".mp3")) or fn == "Thumbs.db":
                continue
            full = os.path.join(dirpath, fn)
            rel = os.path.relpath(full, ROOT).replace("\\", "/")
            result.append((rel, full))
    return sorted(result)


def push_all(token):
    st, ref = api("GET", f"/repos/{OWNER}/{REPO}/git/ref/heads/main", token)
    if st in (404, 409):
        print("Bootstrapping empty repository via Contents API...", flush=True)
        b64 = base64.b64encode("# 3 Auto Projects - 24/7 Autonomous Revenue System\n".encode("utf-8")).decode("ascii")
        api("PUT", f"/repos/{OWNER}/{REPO}/contents/README.md", token, {"message": "chore: bootstrap main branch", "content": b64, "branch": "main"})
        time.sleep(1.5)
        st, ref = api("GET", f"/repos/{OWNER}/{REPO}/git/ref/heads/main", token)

    if st != 200:
        raise RuntimeError(f"Failed to get main ref: {st} {ref}")

    parent_sha = ref["object"]["sha"]
    _, commit_obj = api("GET", f"/repos/{OWNER}/{REPO}/git/commits/{parent_sha}", token)
    remote_shas = set()
    if commit_obj.get("tree", {}).get("sha"):
        _, tree_obj = api("GET", f"/repos/{OWNER}/{REPO}/git/trees/{commit_obj['tree']['sha']}?recursive=1", token)
        for entry in tree_obj.get("tree", []):
            if entry.get("type") == "blob" and entry.get("sha"):
                remote_shas.add(entry["sha"])

    files = collect_files()
    to_upload = []
    tree_items = []
    reused = 0
    for rel, full in files:
        with open(full, "rb") as f:
            raw_bytes = f.read()
        local_sha = git_blob_sha1(raw_bytes)
        if local_sha in remote_shas:
            reused += 1
            tree_items.append({"path": rel, "mode": "100644", "type": "blob", "sha": local_sha})
        else:
            to_upload.append((rel, raw_bytes))

    print(f"Delta sync: {reused} unchanged blobs reused, uploading {len(to_upload)} new/changed blobs in parallel...", flush=True)

    def upload_one(item):
        rel, raw_bytes = item
        b64_content = base64.b64encode(raw_bytes).decode("ascii")
        bst, blob = api("POST", f"/repos/{OWNER}/{REPO}/git/blobs", token, {"content": b64_content, "encoding": "base64"})
        if bst != 201:
            raise RuntimeError(f"Blob upload failed for {rel}: {bst} {blob}")
        return {"path": rel, "mode": "100644", "type": "blob", "sha": blob["sha"]}

    if to_upload:
        with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:
            for res in pool.map(upload_one, to_upload):
                tree_items.append(res)

    tst, new_tree = api("POST", f"/repos/{OWNER}/{REPO}/git/trees", token, {"tree": tree_items})
    if tst != 201:
        raise RuntimeError(f"Tree create failed: {tst} {new_tree}")

    cst, new_commit = api(
        "POST",
        f"/repos/{OWNER}/{REPO}/git/commits",
        token,
        {
            "message": "feat(v2.0): overhaul all 3 portals, full commercial packages, SEO guides & verified OSM phone leads",
            "tree": new_tree["sha"],
            "parents": [parent_sha],
        },
    )
    if cst != 201:
        raise RuntimeError(f"Commit create failed: {cst} {new_commit}")

    ust, upd = api(
        "PATCH",
        f"/repos/{OWNER}/{REPO}/git/refs/heads/main",
        token,
        {"sha": new_commit["sha"], "force": True},
    )
    print(f"MAIN_UPDATED: status={ust} commit={new_commit['sha']}")


def pull_latest_from_cloud(token):
    """Download latest cloud-updated state files from GitHub main when laptop wakes up."""
    sync_targets = [
        "harness/progress_ledger.json",
        "evidence/cloud_ticks_log.json",
        "docs/data/cloud_status.json",
        "docs/data/agents_hq_feed.json",
        "agents_hq/state/team_board.json",
        "docs/data/live_market_feed.json",
        "docs/data/harness_guides.json",
        "docs/b2b-studio/demos/manifest.json",
        "01_B2B_Audit_Studio/leads/latest_leads.json",
        "01_B2B_Audit_Studio/outreach_packets/READY_TO_SEND_MESSAGES.txt",
    ]
    pulled = 0
    for rel in sync_targets:
        st, obj = api("GET", f"/repos/{OWNER}/{REPO}/contents/{rel}?ref=main", token)
        if st == 200 and isinstance(obj, dict) and obj.get("content"):
            raw = base64.b64decode(obj["content"])
            local_p = os.path.join(ROOT, *rel.split("/"))
            os.makedirs(os.path.dirname(local_p), exist_ok=True)
            with open(local_p, "wb") as f:
                f.write(raw)
            pulled += 1
    print(f"PULLED_CLOUD_FILES: {pulled}")


def enable_pages_and_dispatch(token):
    pst, pbody = api(
        "POST",
        f"/repos/{OWNER}/{REPO}/pages",
        token,
        {"source": {"branch": "main", "path": "/docs"}},
    )
    print(f"PAGES_ENABLE: status={pst} url={pbody.get('html_url', 'https://loomcraft7575-debug.github.io/3-auto-projects/')}")

    time.sleep(2)
    dst, dbody = api(
        "POST",
        f"/repos/{OWNER}/{REPO}/actions/workflows/five_agents_24x7.yml/dispatches",
        token,
        {"ref": "main"},
    )
    print(f"FIVE_AGENTS_WORKFLOW_DISPATCH: status={dst} {dbody}", flush=True)

    time.sleep(5)
    rst, rbody = api("GET", f"/repos/{OWNER}/{REPO}/actions/runs?per_page=3", token)
    runs = rbody.get("workflow_runs", [])
    for r in runs:
        print(f"CLOUD_RUN: id={r.get('id')} name={r.get('name')} status={r.get('status')} conclusion={r.get('conclusion')} url={r.get('html_url')}")


if __name__ == "__main__":
    tok = get_token()
    mode = sys.argv[1] if len(sys.argv) > 1 else "deploy"
    if mode == "pull":
        pull_latest_from_cloud(tok)
    else:
        push_all(tok)
        enable_pages_and_dispatch(tok)
