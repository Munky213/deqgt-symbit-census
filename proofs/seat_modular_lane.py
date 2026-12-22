#!/usr/bin/env python3
"""Public modular checks and separately labelled historical fixture replay."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from proof_common import ROOT, PASS, FAIL, NOT_RUNNABLE, result, module_main

LANE = ROOT / "framework_corrected"
FIXTURE = LANE / "fixtures" / "widened-bareiss-927.json"
sys.path.insert(0, str(LANE))
from test_modular_bareiss import census_a, census_b, census_c
from reviewer_modular_census import run_census


def counted(seat, actual, expected, note, first_failure=None):
    if first_failure is not None:
        note += f"; first failure: {first_failure!r}"
    ok = actual == expected
    return result(seat, f"{actual[0]}:{actual[1]}", f"{expected[0]}:{expected[1]}",
                  "0:1" if ok else "1:1", PASS if ok else FAIL, note)


def run():
    if FIXTURE.is_file():
        original = counted("6 widened Bareiss fixture replay", census_a(FIXTURE),
                           (927, 927), "execution only; original fixture provenance is separate")
    else:
        original = result("6 widened Bareiss fixture replay", "original fixture not shipped",
                          "927:927 historical cases", "—", NOT_RUNNABLE,
                          "the fresh generated checks are not the original widened fixture")
    b, c = census_b(), census_c()
    old_ok = b[:2] == (304, 304) and c == (102, 102)
    bundled = result("7 bundled modular determinant cases",
                     f"{b[0]}:{b[1]} at n=8; {c[0]}:{c[1]} at n=16",
                     "304:304 and 102:102", "0:1" if old_ok else "1:1",
                     PASS if old_ok else FAIL, "modular lane compared with exact Bareiss")
    fresh = [counted(f"{i} {name}", (good, total), (n, n),
                     "seed 20261221; modular vs Bareiss vs rational elimination", witness)
             for (i, n), (name, good, total, witness) in
             zip(((40, 309), (41, 309), (42, 309), (43, 927)), run_census(), strict=True)]
    return [original, bundled, *fresh]


if __name__ == "__main__":
    module_main(run())
