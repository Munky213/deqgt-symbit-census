#!/usr/bin/env python3
"""Ledger seat 8 -- the reversible automaton, 512:512.

Runs framework_corrected/fixed_ca_check.py. That harness computes
its verdicts inside grade() and prints them, discarding the returned
booleans -- no assertion, no nonzero exit (the ChatGPT audit's
finding, exact). This runner parses the three printed grade lines
and asserts bijectivity and the exact round trip on all three forms
here.
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from proof_common import ROOT, PASS, FAIL, result, run_cmd, module_main


def run():
    code, out = run_cmd(
        [sys.executable, ROOT / "framework_corrected" / "fixed_ca_check.py"],
        cwd=ROOT, timeout=600)
    lines = re.findall(
        r"bijective over 512 states: (True|False); "
        r"R\^-1\(R\(S\)\) == S for all S: (True|False); fixed points: (\d+)",
        out)
    fixed = [int(f) for _, _, f in lines]
    ok = (len(lines) == 3
          and all(b == "True" and r == "True" for b, r, _ in lines)
          and fixed == [64, 64, 8])
    return [result(
        "8 reversible automaton",
        "3:1 step forms bijective over 512:512 states, round trip exact; "
        "fixed points 64:512, 64:512, 8:512" if ok else
        "grade lines parsed: %s" % (lines,),
        "512:512, all three forms, fixed points 64, 64, 8",
        "0:1" if ok else "1:1",
        PASS if ok else FAIL,
        "harness discards its own booleans; the verdict is asserted here",
    )]


if __name__ == "__main__":
    module_main(run())
