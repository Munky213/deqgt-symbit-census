#!/usr/bin/env python3
"""Ledger seat 15 -- the zero-drift CBOR manifest, 6:6 seats.

Copies the hand-in dossier's verifier (desk-audited 2026-12-08,
seal 9d03edd8…) to a scratch directory -- it writes its ledger and
manifest beside itself -- runs it, and asserts on its printed
verdicts: SEATS PASSED 6:6, payload 4742:1 bytes, round-trip byte
mismatch 0:1, fold mismatch 0:1. The regenerated manifest must also
be byte-identical to the custody manifest (SHA-256 821865b5…).
"""
import re
import shutil
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from proof_common import (DESK, PASS, FAIL, NOT_RUNNABLE, result,
                          run_cmd, sha256_file, module_main)

SRC = (DESK / "research_notes" / "gemini-zero-drift-dossier-audit-2026-12-08"
       / "custody" / "symbit_cbor_lossless_verifier.py")
MANIFEST_SHA256 = ("821865b5ce7b2abdd14d4b9e8bca63f3bad1d888967624bb929cc"
                   "d10272039ca")


def run():
    seat = "15 zero-drift CBOR manifest"
    if not SRC.exists():
        return [result(seat, "verifier absent at its desk seat",
                       "6:6 seats, mismatch 0:1", "—", NOT_RUNNABLE,
                       "custody seat stands on the author's desk only")]
    with tempfile.TemporaryDirectory(prefix="symbit_cbor_") as td:
        td = Path(td)
        shutil.copyfile(SRC, td / SRC.name)
        code, out = run_cmd([sys.executable, td / SRC.name], cwd=td,
                            timeout=600)
        seats = re.search(r"SEATS PASSED: 6:6", out)
        size = re.search(r"CBOR BYTE LENGTH: 4742:1", out)
        rt = re.search(r"ROUND-TRIP BYTE MISMATCH: 0:1", out)
        fold = re.search(r"DELTA-512 FOLD MISMATCH: 0:1", out)
        manifest = td / "symbit_zero_drift_cbor_manifest.txt"
        manifest_ok = (manifest.exists()
                       and sha256_file(manifest) == MANIFEST_SHA256)
        ok = (code == 0 and seats and size and rt and fold and manifest_ok)
        return [result(
            seat,
            "6:6 seats, payload 4742:1 bytes, round-trip mismatch 0:1, "
            "regenerated manifest byte-identical" if ok else
            "verifier output or manifest mismatch",
            "6:6 seats, payload 4742:1 bytes, mismatch 0:1",
            "0:1" if ok else "1:1",
            PASS if ok else FAIL,
            "RFC 8949 deterministic CBOR; seal 9d03edd8…",
        )]


if __name__ == "__main__":
    module_main(run())
