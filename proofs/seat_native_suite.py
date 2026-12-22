#!/usr/bin/env python3
"""Ledger seat 2 -- the native macro-wrapper suite.

Runs the package's own unittest suite and asserts on the parsed
verdict. The suite's own exit code is not the evidence; the parsed
count is, and this runner asserts it.

Count history, preserved and never merged: the runner expectation
stood at 46:46 when the ledger line was struck; the suite then grew
to 62:62 (executed at HEAD f8adbfbd by the desk and by the preflight
alike); the preflight fix pass of 2026-12-21 added 5:1 regression
tests for its four checks, and the executed count now stands at
67:67. This runner asserts the current executed count and requires
the executed tests to succeed.
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from proof_common import ROOT, PASS, FAIL, result, run_cmd, module_main

WRAPPER = (ROOT / "native_harness" / "working"
           / "DEQGT_Symbit_Macro_Wrapper_v1")


def run():
    code, out = run_cmd(
        [sys.executable, "-m", "unittest", "discover", "-s", "tests"],
        cwd=WRAPPER, timeout=600)
    m = re.search(r"Ran (\d+) tests", out)
    ran = int(m.group(1)) if m else 0
    ok = code == 0 and ran == 67 and "\nOK" in out
    return [result(
        "2 native macro-wrapper suite",
        "%d:67 tests ran, %s" % (ran, "OK" if "\nOK" in out else "not OK"),
        "67:67 tests, OK",
        "0:1" if ok else "1:1",
        PASS if ok else FAIL,
        "count history on the face: 46:46 struck, 62:62 executed, "
        "67:67 after the 2026-12-21 preflight regression tests",
    )]


if __name__ == "__main__":
    module_main(run())
