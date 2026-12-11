#!/usr/bin/env python3
"""Ledger seats 11 and 12 -- the fork's naming and the Merkle fix.

Seat 12 executed here, at property size:
  (a) the repository's own merkle_root.py -- its rule promotes the
      odd leaf unchanged and never duplicates it, so the forged
      four-leaf list cannot reach the three-leaf root, and the odd
      leaf's membership proof recomputes the root;
  (b) the RFC 6962 form the Bench 6 revision carries (0x00 leaf
      prefix, 0x01 node prefix, odd node promoted) -- the same
      anti-malleability property, computed from the rule itself.
Seat 11 is custody: the revised benchmark script (SHA256-Feistel-40)
is verified against the digest the fix record carries; its staged
re-execution proof stands in that record (seal 1c0e920e…).
"""
import hashlib
import importlib.util
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from proof_common import (ROOT, DESK, PASS, FAIL, NOT_RUNNABLE, result,
                          sha256_file, module_main)

REVISED = (DESK / "research_notes" / "oaert-synthesis-audit-2026-12-10"
           / "fixed" / "deqgt_symbit_full_benchmark_rev2026-12-10.py")
REVISED_SHA256 = ("5899ab1c52ed8b890d27243d66118a0ec4f5f232"
                  "b59c34cab4aba890477e5d58")


def _load_merkle():
    spec = importlib.util.spec_from_file_location(
        "symbit_merkle", ROOT / "merkle_root.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _h(b):
    return hashlib.sha256(b).digest()


def _rfc6962_root(leaves):
    level = [_h(b"\x00" + leaf) for leaf in leaves]
    while len(level) > 1:
        nxt = []
        for i in range(0, len(level) - 1, 2):
            nxt.append(_h(b"\x01" + level[i] + level[i + 1]))
        if len(level) % 2 == 1:
            nxt.append(level[-1])
        level = nxt
    return level[0]


def run():
    results = []
    mk = _load_merkle()
    leaves = [_h(b"tick-1"), _h(b"tick-2"), _h(b"tick-3")]
    root3 = mk.root_of(leaves)
    root4 = mk.root_of(leaves + [leaves[-1]])
    path = mk.proof_for(leaves, 2)
    proof_ok = mk.root_from_proof(leaves[2], path) == root3
    r3 = _rfc6962_root([b"tick-1", b"tick-2", b"tick-3"])
    r4 = _rfc6962_root([b"tick-1", b"tick-2", b"tick-3", b"tick-3"])
    ok = root3 != root4 and proof_ok and r3 != r4
    results.append(result(
        "12 merkle domain separation",
        "repo rule: root([t1,t2,t3]) != root([t1,t2,t3,t3]) and the odd "
        "leaf's proof recomputes the root; RFC 6962 form: roots distinct",
        "the CVE-2012-2459 duplication collision dead under both rules",
        "0:1" if ok else "1:1",
        PASS if ok else FAIL,
        "in the revised Bench 6 the killed pair stands at 92457829… / dae1c06c…",
    ))
    if REVISED.exists():
        got = sha256_file(REVISED)
        ok = got == REVISED_SHA256
        results.append(result(
            "11 SHA256-Feistel-40 fork (custody)",
            "revised script SHA-256 %s…" % got[:16],
            "revised script SHA-256 5899ab1c…",
            "0:1" if ok else "1:1",
            PASS if ok else FAIL,
            "custody verified; the staged re-execution proof stands in the "
            "fix record (seal 1c0e920e…)",
        ))
    else:
        results.append(result(
            "11 SHA256-Feistel-40 fork (custody)",
            "revised script absent at its desk seat",
            "revised script SHA-256 5899ab1c…",
            "—", NOT_RUNNABLE,
            "custody seat stands on the author's desk only",
        ))
    return results


if __name__ == "__main__":
    module_main(run())
