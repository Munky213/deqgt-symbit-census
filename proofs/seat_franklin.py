#!/usr/bin/env python3
"""Ledger seats 22, 23, and 25 -- Franklin's squares and the
anti-symplectic seat.

Runs the desk's own execution scripts (franklin_squares.py,
franklin_bent.py) and asserts on their printed verdicts: both
squares close on rows, columns, halves, blocks, and the bent class;
the straight diagonals stand refused at their counted values on the
same lines. Seat 25 is computed here from the record's own F1 grid
(read as data, by ast): the 180-degree rotation as the exact
reversal permutation P on the flattened square, tested against the
canonical 64-dimensional symplectic form -- P^T Omega P = -Omega,
det P = +1:1, P^2 = I. Bijectivity does not prove symplecticity;
this seat is the proof of that sentence.
"""
import ast
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from proof_common import (DESK, PASS, FAIL, NOT_RUNNABLE, result,
                          run_cmd, module_main)

EXEC_DIR = DESK / "research_notes" / "benjamin-franklin-toolkit-2026-12-10" / "execution"


def _section(out, start_marker, end_marker=None):
    i = out.find(start_marker)
    if i < 0:
        return ""
    j = out.find(end_marker, i) if end_marker else len(out)
    return out[i:j if j > i else len(out)]


def run():
    results = []
    sq = EXEC_DIR / "franklin_squares.py"
    bent = EXEC_DIR / "franklin_bent.py"
    if not sq.exists() or not bent.exists():
        for seat in ("22 franklin 8x8 square", "23 franklin 16x16 square",
                     "25 anti-symplectic rotation"):
            results.append(result(
                seat, "execution scripts absent at their desk seat",
                "the counted seats of the Franklin benchmark", "—",
                NOT_RUNNABLE, "custody seat stands on the author's desk only"))
        return results

    _, out = run_cmd([sys.executable, sq], cwd=EXEC_DIR, timeout=600)
    _, outb = run_cmd([sys.executable, bent], cwd=EXEC_DIR, timeout=600)

    f1 = _section(out, "=== Franklin 8x8", "=== Franklin 16x16")
    f3 = _section(out, "=== Franklin 16x16", "=== Inoculation")
    ok1 = ("rows all magic: True" in f1 and "cols all magic: True" in f1
           and "main diagonal: 228 | anti-diagonal: 292" in f1
           and "corners+centre: 260" in f1
           and "wraparound 2x2 blocks all = 130: True (64 blocks" in f1
           and outb.count("32:64 placements sum to 260") == 4)
    results.append(result(
        "22 franklin 8x8 square",
        "rows/columns 260:1, halves 130:1, wraparound blocks 130:1 at 64:64, "
        "bent class 260:1 at 32:64 per orientation" if ok1 else
        "printed verdicts incomplete: %s" % f1[:200],
        "260:1 closure; straight diagonals refused at 228:1 and 292:1",
        "0:1" if ok1 else "1:1",
        PASS if ok1 else FAIL,
        "straight diagonals DO NOT STAND as magic -- on the same line",
    ))
    ok3 = ("rows all magic: True" in f3 and "cols all magic: True" in f3
           and "main diagonal: 1928 | anti-diagonal: 2184" in f3
           and "corners+centre: 1028" in f3
           and "F3 contiguous 4x4 blocks all = 2056: True (169 blocks" in out
           and outb.count("128:256 placements sum to 2056") == 4)
    results.append(result(
        "23 franklin 16x16 square",
        "rows/columns 2056:1, halves 1028:1, 4x4 windows 2056:1 at 169:169, "
        "bent class 2056:1 at 128:256" if ok3 else
        "printed verdicts incomplete: %s" % f3[:200],
        "2056:1 closure; straight diagonals refused at 1928:1 and 2184:1",
        "0:1" if ok3 else "1:1",
        PASS if ok3 else FAIL,
        "straight diagonals DO NOT STAND as magic -- on the same line",
    ))

    # Seat 25: the reversal permutation against the canonical form.
    tree = ast.parse(sq.read_text())
    grid = None
    for node in tree.body:
        if (isinstance(node, ast.Assign)
                and isinstance(node.targets[0], ast.Name)
                and node.targets[0].id == "F1"):
            grid = ast.literal_eval(node.value)
    n = 8
    perm = [ (n - 1 - (k // n)) * n + (n - 1 - (k % n)) for k in range(64) ]
    inversions = sum(1 for i in range(64) for j in range(i + 1, 64)
                     if perm[i] > perm[j])
    det = -1 if inversions % 2 else 1
    p_squared = all(perm[perm[k]] == k for k in range(64))

    def omega(a, b):
        if a < 32 and b == a + 32:
            return 1
        if a >= 32 and b == a - 32:
            return -1
        return 0

    anti = all(omega(perm[i], perm[j]) == -omega(i, j)
               for i in range(64) for j in range(64))
    flat = sorted(x for row in grid for x in row) if grid else []
    ok = anti and det == 1 and p_squared and flat == list(range(1, 65))
    results.append(result(
        "25 anti-symplectic rotation",
        "P^T Omega P = -Omega over the full 64:64 form; det P = +1:1; "
        "P^2 = I" if ok else "form test failed",
        "anti-symplectic, unimodular, bijective -- the negative seat",
        "0:1" if ok else "1:1",
        PASS if ok else FAIL,
        "bijectivity does not prove symplecticity",
    ))
    return results


if __name__ == "__main__":
    module_main(run())
