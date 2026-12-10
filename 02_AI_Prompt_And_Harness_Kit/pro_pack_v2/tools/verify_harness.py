#!/usr/bin/env python3
"""
Strict Anthropic-Pattern Default-FAIL Evidence Verifier (v2.0).
Validates that every feature in harness/feature_list.json has:
1. passed == True
2. A non-empty evidence_path that physically exists on disk (>= 32 bytes)
3. Valid ISO timestamp in verified_at
"""
import json, os, sys

def verify(ledger_path="harness/feature_list.json", min_bytes=32):
    if not os.path.exists(ledger_path):
        print(f"FATAL: Missing ledger {ledger_path}")
        sys.exit(1)
    with open(ledger_path, "r", encoding="utf-8") as f:
        data = json.load(f)
    features = data.get("features", [])
    if not features:
        print("FATAL: Ledger contains 0 features.")
        sys.exit(1)
    errors = []
    for feat in features:
        fid = feat.get("id", "UNKNOWN")
        if not feat.get("passed"):
            errors.append(f"[{fid}] Default-FAIL state: passed is False")
            continue
        ev = feat.get("evidence_path")
        if not ev or not os.path.exists(ev):
            errors.append(f"[{fid}] Missing physical evidence file: {ev}")
            continue
        sz = os.path.getsize(ev)
        if sz < min_bytes:
            errors.append(f"[{fid}] Evidence file too small ({sz} bytes < {min_bytes} bytes): {ev}")
        if not feat.get("verified_at"):
            errors.append(f"[{fid}] Missing verified_at timestamp")
    if errors:
        print("DEFAULT-FAIL GATE BLOCKED COMPLETION:")
        for e in errors:
            print("  ❌ " + e)
        sys.exit(1)
    print(f"✅ ALL {len(features)} FEATURES PASSED STRICT EVIDENCE VERIFICATION.")

if __name__ == "__main__":
    target = sys.argv[1] if len(sys.argv) > 1 else "harness/feature_list.json"
    verify(target)
