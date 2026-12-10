#!/usr/bin/env python3
"""Default-FAIL Evidence Verifier for Long-Running AI Agents."""
import json, os, sys

def verify(ledger_path="harness/feature_list.json"):
    with open(ledger_path, "r", encoding="utf-8") as f:
        data = json.load(f)
    failed = []
    for feat in data.get("features", []):
        ev = feat.get("evidence_path")
        if feat.get("passed"):
            if not ev or not os.path.exists(ev):
                failed.append(f"{feat['id']}: Marked passed=true WITHOUT existing evidence file ({ev})!")
        else:
            failed.append(f"{feat['id']}: Still pending (passed=false)")
    if failed:
        print("VERIFICATION FAILED:\n" + "\n".join(" - " + x for x in failed))
        sys.exit(1)
    print(f"ALL {len(data.get('features', []))} FEATURES VERIFIED WITH CONCRETE EVIDENCE.")

if __name__ == "__main__":
    verify()
