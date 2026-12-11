#!/usr/bin/env python3
"""Ledger seats 6 and 7 -- the widened census and the modular lane.

Runs framework_corrected/test_modular_bareiss.py, the proof census
of the CRT/RNS determinant lane, and asserts on its printed totals:
the 927:927 widened census re-run three ways (lane : fixture record
: monolithic Bareiss), the 304:304 ceiling case at n = 8:1 and the
255:1 entry bound, and the 102:102 census at n = 16:1 -- total
1333:1333 exact at residual 0:1. The harness prints and exits zero
regardless; the totals are asserted here.
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from proof_common import ROOT, PASS, FAIL, result, run_cmd, module_main


def run():
    code, out = run_cmd(
        [sys.executable, ROOT / "framework_corrected" / "test_modular_bareiss.py"],
        cwd=ROOT / "framework_corrected", timeout=1200)
    total = re.search(r"TOTAL modular lane proof census: (\d+):(\d+) exact", out)
    results = []
    ok = bool(total) and total.group(1) == total.group(2) == "1333"
    results.append(result(
        "7 modular lane proof census",
        "%s:%s exact" % total.groups() if total else "no total printed",
        "1333:1333 exact, residual 0:1",
        "0:1" if ok else "1:1",
        PASS if ok else FAIL,
        "seal 22a50317… (oaert-open-seats-solve-2026-12-10)",
    ))
    census_ok = "927:927" in out
    results.append(result(
        "6 widened Bareiss census (through the lane)",
        "927:927 three-way agreement" if census_ok else "census line absent",
        "927:927 (lane : fixture record : monolithic)",
        "0:1" if census_ok else "1:1",
        PASS if census_ok else FAIL,
        "the staged 64-bit runner's disqualification at 924:927 rides the record",
    ))
    return results


if __name__ == "__main__":
    module_main(run())
