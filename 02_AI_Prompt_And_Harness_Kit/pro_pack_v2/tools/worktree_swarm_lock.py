#!/usr/bin/env python3
"""
Multi-Agent Git Worktree Swarm File-Lock Registry & Isolation Manager.
Prevents parallel AI coding agents (Claude Code / Antigravity / Codex) from overwriting
the same files simultaneously across sessions.
"""
import argparse, json, os, subprocess, sys
from datetime import datetime, timezone

LOCK_FILE = ".agent_worktree_locks.json"

def load_locks():
    if os.path.exists(LOCK_FILE):
        with open(LOCK_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return {"locks": {}}

def save_locks(data):
    with open(LOCK_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)

def acquire(agent_id, paths):
    data = load_locks()
    conflicts = []
    for p in paths:
        owner = data["locks"].get(p)
        if owner and owner["agent_id"] != agent_id:
            conflicts.append(f"{p} (locked by {owner['agent_id']} at {owner['locked_at']})")
    if conflicts:
        print("LOCK_CONFLICT:\n" + "\n".join(" - " + c for c in conflicts))
        sys.exit(2)
    now = datetime.now(timezone.utc).isoformat()
    for p in paths:
        data["locks"][p] = {"agent_id": agent_id, "locked_at": now}
    save_locks(data)
    print(f"LOCK_ACQUIRED: {agent_id} -> {len(paths)} path(s)")

def release(agent_id):
    data = load_locks()
    before = len(data["locks"])
    data["locks"] = {k: v for k, v in data["locks"].items() if v["agent_id"] != agent_id}
    save_locks(data)
    print(f"LOCK_RELEASED: {agent_id} ({before - len(data['locks'])} path(s) freed)")

def spawn_worktree(agent_id, base_branch="main"):
    wt_dir = os.path.join("..", f"wt_{agent_id}")
    branch = f"agent/{agent_id}"
    subprocess.check_call(["git", "worktree", "add", "-b", branch, wt_dir, base_branch])
    print(f"WORKTREE_READY: {wt_dir} on branch {branch}")

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    p_acq = sub.add_parser("acquire"); p_acq.add_argument("--agent", required=True); p_acq.add_argument("paths", nargs="+")
    p_rel = sub.add_parser("release"); p_rel.add_argument("--agent", required=True)
    p_spw = sub.add_parser("spawn"); p_spw.add_argument("--agent", required=True); p_spw.add_argument("--base", default="main")
    args = ap.parse_args()
    if args.cmd == "acquire": acquire(args.agent, args.paths)
    elif args.cmd == "release": release(args.agent)
    elif args.cmd == "spawn": spawn_worktree(args.agent, args.base)
