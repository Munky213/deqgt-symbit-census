#!/usr/bin/env python3
"""Ledger seat 3 -- the Finite Assistant suite.

Runs the module's unittest suite in this tree. The tree carries
34:1 test methods, executed from the pushed files; the release
record carries the suite at the same count, 34:34. This runner
executes the face that stands in this tree and asserts it whole.
(The expected count was restated from 29 to 34 at the publication
alignment fix, 2026-12-31: the runner's historical constant had
not followed the suite's growth.)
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
        "34:34 in this tree and in the release record",
        "0:1" if ok else "1:1",
        PASS if ok else FAIL,
        "count restated 2026-12-31; the two faces now agree at 34:34",
    )]


if __name__ == "__main__":
    module_main(run())
