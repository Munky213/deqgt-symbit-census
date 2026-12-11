#!/usr/bin/env python3
"""Ledger seat 10 -- the Delta-512 test vectors, canonical ARX seat.

Loads the repository's own seal/seal.py and delta512_vectors.json
and re-executes every vector: the fold of the input words must equal
the recorded digest words and integer, and the unfold of the digest
must return the input exactly (1:1). 4:4 vectors, including the
gnomon entry's seal block end-to-end.
"""
import importlib.util
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from proof_common import ROOT, PASS, FAIL, result, module_main


def _load_seal():
    spec = importlib.util.spec_from_file_location(
        "symbit_seal", ROOT / "seal" / "seal.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def run():
    seal = _load_seal()
    data = json.loads((ROOT / "delta512_vectors.json").read_text())
    consts = seal.round_constants()
    consts_ok = consts == data["round_constants_c1_to_c20"]
    passed = 0
    for v in data["vectors"]:
        folded = seal.delta512_fold(list(v["input_words"]), consts)
        unfolded = seal.delta512_unfold(folded, consts)
        # the vectors file carries digest_int as a decimal string;
        # it is read as the integer it names, never as float dress
        if (folded == v["digest_words"]
                and seal.words_to_int(folded) == int(v["digest_int"])
                and unfolded == v["input_words"]
                and v["unfold_equals_input"] is True):
            passed += 1
    total = len(data["vectors"])
    ok = consts_ok and passed == total == 4
    return [result(
        "10 delta-512 test vectors (canonical ARX)",
        "%d:%d vectors fold to their recorded digests and unfold 1:1; "
        "round constants %s" % (passed, total,
                                "match" if consts_ok else "MISMATCH"),
        "4:4 vectors, residual 0:1, unfold 1:1",
        "0:1" if ok else "1:1",
        PASS if ok else FAIL,
        "the SHA256-Feistel-40 seat is a different algorithm, unmerged (seat 11)",
    )]


if __name__ == "__main__":
    module_main(run())
