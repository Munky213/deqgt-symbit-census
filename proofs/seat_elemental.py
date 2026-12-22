#!/usr/bin/env python3
"""Ledger seats 13 and 14 -- the elemental bookkeeping harness.

118:118 neutral-to-monocation identities and 17:17 reaction
stoichiometries, formal bookkeeping only (physical validation
NOT RUN -- the fence is printed on the seat's face and in the
harness's own manifest).

Execution path: the harness (benchmark.py from the 2026-12-10
evidence package) needs RDKit for its element seat. The harness and
its three data files are packaged in this repository at
proofs/fixtures/elemental/ (byte-identical to the custody copies;
see PROVENANCE.md there) and are read from that relative path; the
author's desk seat is the fallback. This runner looks for an
RDKit-carrying python among the standing environments, copies the
harness to a scratch directory (it writes its outputs beside
itself), runs it there, and asserts: the printed manifest reads
118:118 PASS and 17:17 PASS, and the regenerated data files are
byte-identical to the custody copies (SHA-256 against the folder's
own SHA256SUMS.txt). If no RDKit python stands on this machine, the
seat degrades honestly: the custody files are digest-verified in
place and the verdict is NOT RUNNABLE HERE -- custody verified,
execution not claimed.
"""
import json
import re
import shutil
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from proof_common import (DESK, PASS, FAIL, NOT_RUNNABLE, result,
                          run_cmd, sha256_file, module_main)

from proof_common import ROOT
_PACKAGED = (ROOT / "proofs" / "fixtures" / "elemental")
_DESK_SEAT = (DESK / "research_notes" / "chatgpt-evidence-2026-12-10"
              / "work" / "electron_memory_research")
SRC = _PACKAGED if (_PACKAGED / "benchmark.py").exists() else _DESK_SEAT
SUMS = {
    "benchmark.py": "e820acba168f20fc121886cb001cc0dfc8d5eeaff2e4b77e11de9bed86b7f515",
    "elements_118.csv": "ee5214b014cb767ca2747795730bc49547ac09c5a2594733d54cd77818b6aada",
    "reaction_benchmarks.json": "505f57afad6038fc9eea521bb02e3f0ced20f4c3a1a0f67bbb68f4392dbcc75a",
    "ledger.json": "70136a7bdedcae981442da797001b6bfebb727bdaf81478567ffbd3cd9b3ac2c",
}
CANDIDATES = [
    DESK / "competitions" / "enveda-casmi-2026" / "venv" / "bin" / "python3",
    DESK / "tools" / "kaggle-venv" / "bin" / "python3",
    DESK / "tools" / "recomb-venv" / "bin" / "python3",
    Path(sys.executable),
]


def _rdkit_python():
    for cand in CANDIDATES:
        if not Path(cand).exists():
            continue
        code, _ = run_cmd([cand, "-c", "from rdkit import Chem"],
                          timeout=60)
        if code == 0:
            return str(cand)
    return None


def _custody_fallback(reason):
    bad = [name for name, want in SUMS.items()
           if not (SRC / name).exists() or sha256_file(SRC / name) != want]
    if bad:
        verdict, residual = FAIL, "1:1"
        executed = "custody digest MISMATCH on: %s" % ", ".join(bad)
    else:
        verdict, residual = NOT_RUNNABLE, "0:1"
        executed = "custody files digest-verified in place (4:4)"
    return [
        result("13 elemental identities", executed, "118:118 PASS",
               residual, verdict, reason),
        result("14 reaction stoichiometries", executed, "17:17 PASS",
               residual, verdict, reason),
    ]


def run():
    if not (SRC / "benchmark.py").exists():
        return _custody_fallback("harness absent at its desk seat")
    py = _rdkit_python()
    if py is None:
        return _custody_fallback(
            "no RDKit-carrying python stands on this machine; custody "
            "verified, execution not claimed")
    with tempfile.TemporaryDirectory(prefix="symbit_elemental_") as td:
        td = Path(td)
        shutil.copyfile(SRC / "benchmark.py", td / "benchmark.py")
        code, out = run_cmd([py, td / "benchmark.py"], cwd=td, timeout=900)
        m = re.search(r'"elements":\s*"(118:118 PASS)"', out)
        r = re.search(r'"reaction_equations":\s*"(17:17 PASS)"', out)
        regen_ok = all(
            (td / name).exists() and sha256_file(td / name) == want
            for name, want in SUMS.items() if name != "benchmark.py")
        ok = code == 0 and bool(m) and bool(r) and regen_ok
        executed = ("harness re-executed under %s; regenerated data files "
                    "byte-identical 3:3" % Path(py).parent.parent.name
                    if ok else "re-execution or regeneration mismatch")
        return [
            result("13 elemental identities",
                   "118:118 PASS" if m and ok else executed,
                   "118:118 PASS", "0:1" if ok else "1:1",
                   PASS if ok else FAIL,
                   "formal bookkeeping only; physical validation NOT RUN"),
            result("14 reaction stoichiometries",
                   "17:17 PASS" if r and ok else executed,
                   "17:17 PASS", "0:1" if ok else "1:1",
                   PASS if ok else FAIL,
                   "formal bookkeeping only; physical validation NOT RUN"),
        ]


if __name__ == "__main__":
    module_main(run())
