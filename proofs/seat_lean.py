#!/usr/bin/env python3
"""Ledger seats 16-21 -- the six Lean theorems at their axiom seats.

Custody-verifies the solved SymbitInvariants.lean (SHA-256
7f96abb6…), then compiles it with the record's own toolchain --
Lean 4.35.0, pure core, no Mathlib -- and asserts on the kernel's
own #print axioms output: four theorems on no axioms, two on
[propext] only. The hand-in's "zero axioms, not even propext" dress
DOES NOT STAND for the two universal theorems, and that refusal is
part of this seat: if a future compile ever printed no axioms for
them, or any axiom beyond propext for any of the six, this runner
fails.
"""
import shutil
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from proof_common import (DESK, PASS, FAIL, NOT_RUNNABLE, result,
                          run_cmd, sha256_file, module_main)

SOLVED = (DESK / "research_notes" / "lean-rfc3161-solved-2026-12-09"
          / "SymbitInvariants.lean")
SOLVED_SHA256 = ("7f96abb6abaf9cb1039145b99e23a1c5bbc223753d9569000510871a"
                 "69ccab3f")
LEAN = Path("/home/hatch/.elan/toolchains/leanprover--lean4---v4.35.0"
            "/bin/lean")
EXPECTED = {
    "boris_cayley_unitary_universal": "[propext]",
    "rotor_3_to_8_zero_residual": "none",
    "rotor_355_to_113_zero_residual": "none",
    "janus_det_is_one": "none",
    "janus_roundtrip_universal": "[propext]",
    "scaled_hilbert6_bareiss_det": "none",
}
NAMES = {
    "boris_cayley_unitary_universal": "16 lean theorem 1 (boris_cayley)",
    "rotor_3_to_8_zero_residual": "17 lean theorem 2 (rotor 3 to 8)",
    "rotor_355_to_113_zero_residual": "18 lean theorem 3 (rotor 355 to 113)",
    "janus_det_is_one": "19 lean theorem 4 (janus det)",
    "janus_roundtrip_universal": "20 lean theorem 5 (janus roundtrip)",
    "scaled_hilbert6_bareiss_det": "21 lean theorem 6 (hilbert6 bareiss det)",
}


def _parse_axioms(out):
    got = {}
    for line in out.splitlines():
        line = line.strip()
        for name in EXPECTED:
            if ("'Symbit.%s'" % name) in line:
                if "does not depend on any axioms" in line:
                    got[name] = "none"
                elif "depends on axioms: [propext]" in line:
                    got[name] = "[propext]"
                else:
                    got[name] = "OTHER: %s" % line
    return got


def run():
    if not SOLVED.exists():
        return [result(NAMES[k], "solved file absent at its desk seat",
                       "compiles clean; axioms %s" % v, "—", NOT_RUNNABLE,
                       "custody seat stands on the author's desk only")
                for k, v in EXPECTED.items()]
    digest = sha256_file(SOLVED)
    if digest != SOLVED_SHA256:
        return [result(NAMES[k], "solved file digest MISMATCH",
                       "compiles clean; axioms %s" % v, "1:1", FAIL,
                       "custody digest mismatch against the ledger")
                for k, v in EXPECTED.items()]
    if not LEAN.exists():
        return [result(NAMES[k], "Lean 4.35.0 toolchain absent",
                       "compiles clean; axioms %s" % v, "0:1", NOT_RUNNABLE,
                       "custody digest verified; execution not claimed")
                for k, v in EXPECTED.items()]
    with tempfile.TemporaryDirectory(prefix="symbit_lean_") as td:
        td = Path(td)
        shutil.copyfile(SOLVED, td / SOLVED.name)
        code, out = run_cmd([LEAN, td / SOLVED.name], cwd=td, timeout=1800)
    got = _parse_axioms(out)
    results = []
    for name, want in EXPECTED.items():
        seen = got.get(name, "NOT PRINTED")
        ok = code == 0 and seen == want
        note = ""
        if name in ("boris_cayley_unitary_universal",
                    "janus_roundtrip_universal"):
            note = ("the zero-axiom dress for this theorem DOES NOT STAND; "
                    "[propext] is core's own, inherited, not added")
        if name == "scaled_hilbert6_bareiss_det":
            note = "determinant 2435091120:1 by kernel evaluation"
        results.append(result(
            NAMES[name],
            "kernel verdict: axioms %s" % seen,
            "compiles clean (exit 0:1); axioms %s" % want,
            "0:1" if ok else "1:1",
            PASS if ok else FAIL,
            note,
        ))
    return results


if __name__ == "__main__":
    module_main(run())
