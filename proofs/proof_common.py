#!/usr/bin/env python3
"""Shared machinery for the proof observable system.

Every seat runner returns result dicts of one shape and prints them in
one format:

    seat      -- the ledger seat's name
    executed  -- what the runner actually executed or verified, as a count
    expected  -- the count the sealed record holds for the seat
    residual  -- the exact residual of the check (0:1 when closed)
    verdict   -- PASS / FAIL / NOT RUNNABLE HERE / OPEN
    note      -- the fence, the face, or the reason, in one line

The law of this system, stated once and enforced in run_all_proofs:
a checker that prints a failure and exits zero is a defect. Every
runner asserts its verdicts and exits nonzero when any seat FAILs.
A custody digest mismatch is a FAIL. A seat whose instrument does
not stand on this machine is NOT RUNNABLE HERE -- custody verified,
execution not claimed -- never a silent pass.

Stdlib only. Integers and ratios only in verdicts.
"""
import hashlib
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent          # repository root
DESK = Path("/home/hatch/workspace")                   # the author's desk

PASS = "PASS"
FAIL = "FAIL"
NOT_RUNNABLE = "NOT RUNNABLE HERE"
OPEN = "OPEN"


def result(seat, executed, expected, residual, verdict, note=""):
    return {
        "seat": seat,
        "executed": executed,
        "expected": expected,
        "residual": residual,
        "verdict": verdict,
        "note": note,
    }


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def run_cmd(args, cwd=None, timeout=600):
    """Run a command, return (exit_code, combined_output_text)."""
    try:
        p = subprocess.run(
            [str(a) for a in args],
            cwd=str(cwd) if cwd else None,
            capture_output=True, text=True, timeout=timeout,
        )
        return p.returncode, (p.stdout or "") + (p.stderr or "")
    except subprocess.TimeoutExpired:
        return -1, "TIMEOUT after %d seconds" % timeout
    except FileNotFoundError as e:
        return -2, "NOT FOUND: %s" % e


def custody_result(seat, path, expected_sha256, executed_desc, note=""):
    """Observer-stub check: verify a custody file's digest against the
    ledger. Absent file -> NOT RUNNABLE HERE. Mismatch -> FAIL."""
    path = Path(path)
    if not path.exists():
        return result(seat, "custody file absent at its desk seat",
                      executed_desc, "—", NOT_RUNNABLE,
                      note or "custody seat stands on the author's desk only")
    got = sha256_file(path)
    if got != expected_sha256:
        return result(seat, "SHA-256 %s…" % got[:16], executed_desc,
                      "1:1", FAIL,
                      "custody digest MISMATCH against the ledger")
    return result(seat, executed_desc, executed_desc, "0:1", PASS,
                  note or "custody digest verified; execution not claimed")


def print_results(results):
    for r in results:
        print("SEAT %s" % r["seat"])
        print("  executed: %s | expected: %s | residual: %s | verdict: %s"
              % (r["executed"], r["expected"], r["residual"], r["verdict"]))
        if r["note"]:
            print("  note: %s" % r["note"])
    return 1 if any(r["verdict"] == FAIL for r in results) else 0


def module_main(results):
    sys.exit(print_results(results))
