#!/usr/bin/env python3
"""Ledger seats 26-30 -- the cross-house and hardware observer stubs.

These seats cannot be re-executed inside this repository: another
house's audit is that house's execution, and a quantum processor's
counts are that machine's. The stubs therefore verify custody --
the files the sealed record names, against the digests the ledger
carries -- and print NOT RUNNABLE HERE when the custody seat does
not stand on this machine. Custody verified; execution not claimed.
A digest mismatch is a FAIL, here as everywhere in this system.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from proof_common import (DESK, PASS, FAIL, NOT_RUNNABLE, OPEN, result,
                          sha256_file, custody_result, module_main)

AUDIT_DIR = DESK / "research_notes" / "chatgpt-symbit-independent-audit-2026-12-10"
EVIDENCE_ZIP = DESK / "user" / "files" / "DEQGT_SYMBIT_Conversation_Evidence_2026-12-10.zip"
GEMINI_AUDIT = (DESK / "research_notes"
                / "gemini-first-world-full-audit-review-2026-12-09" / "AUDIT.md")
IQM_RESULT = (DESK / "research_notes" / "iqm-garnet-first-run-2026-11-27"
              / "RUN_RESULT_2026-11-27.md")
IQM_COUNTS = DESK / "user" / "files" / "Symbit_IQM_Quantum_hardware_run.json"
IBM_GATE = (DESK / "research_notes" / "ibm-alpha-omega-run-2026-11-29"
            / "GATE_RECORD.md")


def _iqm():
    seat = "29 iqm garnet hardware runs (observer stub)"
    base = custody_result(seat, IQM_RESULT,
                          "f92f5b4133dba6a43973b202c397287ce88f98ad23dd6d273705a35d78b3e355",
                          "run record digest verified")
    if base["verdict"] != PASS:
        return base
    if not IQM_COUNTS.exists():
        return result(seat, "run record verified; counts file absent",
                      "counts booked whole: 1000:1 shots, 64:1 outcomes",
                      "—", NOT_RUNNABLE,
                      "custody seat stands on the author's desk only")
    data = json.loads(IQM_COUNTS.read_text())
    entry = data[0]
    counts = entry["sorted_counts"]
    total = sum(int(v) for v in counts.values())
    ok = (len(entry["measurement_keys"]) == 6 and len(counts) == 64
          and total == 1000 and int(counts.get("110001", 0)) == 111)
    return result(
        seat,
        "run record digest verified; counts file: 6:1 measurement keys, "
        "64:1 outcomes, total %d:1 shots, round-trip mode seat 110001 at "
        "111:1000" % total if ok else "counts file does not match its seat",
        "counts booked whole: 1000:1 shots, 64:1 outcomes, mode 111:1000",
        "0:1" if ok else "1:1",
        PASS if ok else FAIL,
        "hardware execution not re-runnable here; custody verified",
    )


def _ibm():
    seat = "30 ibm alpha-omega run (observer stub)"
    if not IBM_GATE.exists():
        return result(seat, "gate record absent at its desk seat",
                      "gate record digest verified", "—", NOT_RUNNABLE,
                      "custody seat stands on the author's desk only")
    got = sha256_file(IBM_GATE)
    want = "675194c6a7a8f2ce4a7821e4481dcde4aa6d9d958a23a4c530ed53a85f83143e"
    if got != want:
        return result(seat, "gate record digest MISMATCH",
                      "gate record digest verified", "1:1", FAIL,
                      "custody digest mismatch against the ledger")
    return result(
        seat,
        "gate record digest verified; 0:1 jobs fired, as booked",
        "the seat stands OPEN: stopped at the access gate, no job fired",
        "—", OPEN,
        "authentication DOES NOT STAND through the registered connection; "
        "the key itself ungraded; the workload stands ready behind the gate",
    )


def run():
    return [
        custody_result(
            "26 chatgpt independent audit (observer stub)",
            AUDIT_DIR / "custody" / "symbit_independent_audit_2026-12-10.zip",
            "9645869ffee4a400c2f7b143311173c032b4f5af3fe8b7fe2a1a0fd3fad3b322",
            "audit bundle digest verified against its printed digest",
            "the auditor's execution is that house's; the desk's replay "
            "stands in the benchmark record (seal 520ec2d3…)"),
        custody_result(
            "27 chatgpt evidence package (observer stub)",
            EVIDENCE_ZIP,
            "851150a256cfc8f5a87d1432b7a65d911c00a2d65b452d79c6c64247ce5cec05",
            "evidence package digest verified",
            "census 34:1 seats at ledger seat 27; seal cf35151d…"),
        custody_result(
            "28 gemini full-audit agreements (observer stub)",
            GEMINI_AUDIT,
            "f58adee6ee112752d819ed590d65dbf90a3648b6d55b3e9c6798106c2a3f2c42",
            "review digest verified; agreements 10:1 STANDS in the record",
            "discrepancies stay in the audit record only (seal 1f52cd71…)"),
        _iqm(),
        _ibm(),
    ]


if __name__ == "__main__":
    module_main(run())
