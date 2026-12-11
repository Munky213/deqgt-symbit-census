#!/usr/bin/env python3
"""Ledger seat 9 -- the native ledgers.

Verifies the four append-only ledgers the repository carries: the
record counts (102:102 in each of the three native ledgers, 5:5 in
the demo ledger, 311:311 in total) and each ledger's chain head --
the final entry's sha256 field -- against the heads recorded in
results/independent-ledger-check.json. The 311:311 tally is fenced
on the ledger line as the desk's internal tally; public regeneration
reached 306+10 records, and the byte-identical regeneration seat
stands executed in the desk's record (2026-12-10).
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from proof_common import ROOT, PASS, FAIL, result, module_main

RESULTS = ROOT / "native_harness" / "results"


def run():
    check = {e["path"]: e for e in
             json.loads((RESULTS / "independent-ledger-check.json").read_text())}
    total = 0
    parts = []
    ok = True
    for name in ("native-d3.jsonl", "native-d7.jsonl", "native-d10.jsonl",
                 "demo-ledger.jsonl"):
        lines = (RESULTS / name).read_text().splitlines()
        total += len(lines)
        head = json.loads(lines[-1])["sha256"]
        want = check[name]
        good = len(lines) == want["entries"] and head == want["head"]
        ok = ok and good
        parts.append("%s %d:%d head %s"
                     % (name, len(lines), want["entries"],
                        "match" if head == want["head"] else "MISMATCH"))
    ok = ok and total == 311
    return [result(
        "9 native ledgers",
        "; ".join(parts) + "; total %d:311" % total,
        "102:102 x 3 ledgers, 5:5 demo, 311:311 total, chain heads matching",
        "0:1" if ok else "1:1",
        PASS if ok else FAIL,
        "311:311 fenced as the desk's internal tally (see ledger seat 9)",
    )]


if __name__ == "__main__":
    module_main(run())
