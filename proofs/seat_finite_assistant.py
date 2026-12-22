#!/usr/bin/env python3
"""Ledger seat 3 -- the Finite Assistant suite.

Runs the module's unittest suite in this tree and asserts it whole.

Count history, preserved and never merged: the ledger line was
struck when this staging tree carried 29:1 test methods and the
release record carried 34:34. The tree as it now stands executes
34:34 -- the two faces meet at the executed count, and this runner
asserts it. The historical 29:1 staging face stands in the ledger
line and in this note; it is not rewritten.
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
    ok = code == 0 and ran == 34 and "\nOK" in out
    return [result(
        "3 finite assistant suite",
        "%d:34 tests ran in this tree, %s" % (ran, "OK" if "\nOK" in out
                                              else "not OK"),
        "34:34 executed in this tree (34:34 in the release record)",
        "0:1" if ok else "1:1",
        PASS if ok else FAIL,
        "historical staging face 29:29 preserved on ledger seat 3; "
        "the executed count is asserted, not the struck expectation",
    )]


if __name__ == "__main__":
    module_main(run())
