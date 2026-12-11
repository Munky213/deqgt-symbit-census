#!/usr/bin/env python3
"""Ledger seat 1 -- the gnomon founding seat.

Runs gnomon/desk_execution.py and compares its output byte for byte
with the sealed output the repository carries. The earliest
qualifying entry's own execution: Omega reads and inverse runs for
the named matrices, residual 0:1.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from proof_common import ROOT, PASS, FAIL, result, run_cmd, module_main


def run():
    code, out = run_cmd([sys.executable, ROOT / "gnomon" / "desk_execution.py"],
                        cwd=ROOT, timeout=300)
    sealed = (ROOT / "gnomon" / "desk_execution_output.txt").read_bytes()
    got = out.encode()
    ok = code == 0 and got == sealed
    return [result(
        "1 gnomon founding seat",
        "desk_execution.py output %d:1 bytes, byte-identical to the sealed output"
        % len(got) if ok else "output differs from the sealed output",
        "byte-identical to gnomon/desk_execution_output.txt",
        "0:1" if ok else "1:1",
        PASS if ok else FAIL,
        "seal entry gnomon-symbit-bridge-2026-11-07, chain head 4d06881d…",
    )]


if __name__ == "__main__":
    module_main(run())
