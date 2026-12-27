#!/usr/bin/env python3
"""The proof observable system -- single entry point.

Executes every runnable ledger seat, verifies the custody of every
seat that cannot run here, observes the open seats as booked, and
prints the per-seat verdict table for PROOF_LEDGER.md.

THE LAW OF THIS SYSTEM: a checker that prints a failure and exits
zero is a defect -- the exact defect the ChatGPT independent audit
found in two of this repository's standalone checkers. Here, every
verdict is asserted by this runner: the process exits nonzero if
any seat FAILs, and only then. Harnesses that print without
asserting are parsed for their printed counts and asserted here.

Usage:  python3 proofs/run_all_proofs.py
        (from anywhere; paths resolve from this file)
"""
import importlib
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

MODULES = [
    "seat_gnomon",
    "seat_native_suite",
    "seat_finite_assistant",
    "seat_bareiss",
    "seat_modular_lane",
    "seat_ca",
    "seat_native_ledgers",
    "seat_delta512",
    "seat_merkle",
    "seat_elemental",
    "seat_cbor",
    "seat_lean",
    "seat_franklin",
    "seat_luo_shu",
    "seat_stubs",
    "seat_open_seats",
    "seat_eclipse_1351",
]


def main():
    started = time.time()
    all_results = []
    broken = []
    for name in MODULES:
        try:
            mod = importlib.import_module(name)
            all_results.extend(mod.run())
        except Exception as e:  # a crashed runner is a FAIL, never silent
            broken.append((name, repr(e)))
    print("=" * 78)
    print("SYMBIT PROOF OBSERVABLE SYSTEM -- per-seat verdicts")
    print("=" * 78)
    for r in all_results:
        print("%-52s %s" % (r["seat"], r["verdict"]))
        print("    executed: %s" % r["executed"])
        print("    expected: %s" % r["expected"])
        print("    residual: %s" % r["residual"])
        if r["note"]:
            print("    note: %s" % r["note"])
    for name, err in broken:
        print("%-52s FAIL" % ("runner " + name))
        print("    runner raised: %s" % err)
    counts = {}
    for r in all_results:
        counts[r["verdict"]] = counts.get(r["verdict"], 0) + 1
    fails = counts.get("FAIL", 0) + len(broken)
    print("-" * 78)
    print("seats observed: %d:1 | PASS %d:1 | FAIL %d:1 | "
          "NOT RUNNABLE HERE %d:1 | OPEN %d:1 | wall time %d:1 s"
          % (len(all_results) + len(broken), counts.get("PASS", 0), fails,
             counts.get("NOT RUNNABLE HERE", 0), counts.get("OPEN", 0),
             int(time.time() - started)))
    verdict = "FAIL" if fails else "PASS"
    print("SUITE VERDICT: %s" % verdict)
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
