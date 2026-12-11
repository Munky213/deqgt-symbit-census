#!/usr/bin/env python3
"""Ledger seat 24 -- the Luo Shu rotational inverse, 9:9.

Runs the evidence package's own verifier and asserts on its printed
verdict: LO_SHU 9:9 PASS; INVARIANTS 8:8 PASS; RESIDUAL 0:1.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from proof_common import (DESK, PASS, FAIL, NOT_RUNNABLE, result,
                          run_cmd, module_main)

HARNESS = (DESK / "research_notes" / "chatgpt-evidence-2026-12-10" / "work"
           / "luo_shu_inverse_verify.py")


def run():
    seat = "24 luo shu rotational inverse"
    if not HARNESS.exists():
        return [result(seat, "verifier absent at its desk seat",
                       "9:9 PASS; invariants 8:8; residual 0:1", "—",
                       NOT_RUNNABLE,
                       "custody seat stands on the author's desk only")]
    code, out = run_cmd([sys.executable, HARNESS], cwd=HARNESS.parent,
                        timeout=300)
    ok = (code == 0 and "LO_SHU 9:9 PASS" in out
          and "INVARIANTS 8:8 PASS" in out and "RESIDUAL 0:1" in out)
    return [result(
        seat,
        "9:9 cells recovered; invariants 8:8; residual 0:1" if ok
        else "verifier output: %s" % out.strip()[-200:],
        "9:9 PASS; invariants 8:8 PASS; residual 0:1",
        "0:1" if ok else "1:1",
        PASS if ok else FAIL,
    )]


if __name__ == "__main__":
    module_main(run())
