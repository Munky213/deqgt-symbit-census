#!/usr/bin/env python3
"""Ledger seat 3 -- the Finite Assistant suite.

Runs the module's unittest suite in this tree. The tree carries
29:1 test methods; the release record carries the suite at 34:34.
Both faces are stated on the ledger line; this runner executes the
face that stands in this tree and asserts it whole.
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from proof_common import ROOT, PASS, FAIL, result, run_cmd, module_main


def run():
    code, out = run_cmd(
        [sys.executable, "-m", "unittest", "discover", "-s",
         "finite_assistant"],
        cwd=ROOT, timeout=600)
    m = re.search(r"Ran (\d+) tests", out)
    ran = int(m.group(1)) if m else 0
    ok = code == 0 and ran == 29 and "\nOK" in out
    return [result(
        "3 finite assistant suite",
        "%d:29 tests ran in this tree, %s" % (ran, "OK" if "\nOK" in out
                                              else "not OK"),
        "29:29 in this staging tree (34:34 in the release record)",
        "0:1" if ok else "1:1",
        PASS if ok else FAIL,
        "both faces stated on ledger seat 3; neither merged",
    )]


if __name__ == "__main__":
    module_main(run())
