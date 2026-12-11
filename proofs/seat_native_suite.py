#!/usr/bin/env python3
"""Ledger seat 2 -- the native macro-wrapper suite, 46:46.

Runs the package's own unittest suite and asserts on the parsed
verdict (Ran 46 tests / OK). The suite's own exit code is not the
evidence; the parsed count is, and this runner asserts it.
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
    ok = code == 0 and ran == 46 and "\nOK" in out
    return [result(
        "2 native macro-wrapper suite",
        "%d:46 tests ran, %s" % (ran, "OK" if "\nOK" in out else "not OK"),
        "46:46 tests, OK",
        "0:1" if ok else "1:1",
        PASS if ok else FAIL,
    )]


if __name__ == "__main__":
    module_main(run())
