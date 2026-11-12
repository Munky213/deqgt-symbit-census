#!/usr/bin/env python3
"""
Two-layer seal over the day's computational results.

COURTROOM LAYER (SHA-256): tamper-evident, append-only hash chain over an
explicit manifest of evidence files. Any changed byte breaks the chain.

MUSEUM LAYER (Delta-512, clean-room): a bijective 512-bit permutation --
NOT a hash. A 40-tick Janus cycle of Feistel rounds over eight 64-bit
words folds the seal block (chain head + metadata) into the digest, and
the exact inverse unfolds it again. Reversibility is demonstrated, not
claimed: unfold(fold(x)) == x is checked and reported.

Architecture note (labeled, per the peer-review boundary): the Delta-512
construction below is a clean-room implementation from the absorbed
Delta-512 Origami Fold Digest architecture (bijective reversible fold map,
Janus ledger forward/backward, Toffoli-universal reversible-logic ops,
40-tick Janus cycle). It is NOT a byte-claim about the original source
images; it is an independent realization of the stated architecture.

Stdlib only. Integers and ratios only in all outputs -- no decimals.
Usage: python3 seal.py seal    # build ledger, fold, certificate
       python3 seal.py verify  # recompute chain, report PASS/FAIL per file
"""

import hashlib
import json
import os
import sys
import time

BASE = os.path.expanduser("~/workspace/deqgt")
SEAL_DIR = os.path.join(BASE, "seal")

# ---------------------------------------------------------------------------
# Explicit manifest. If a file is missing it is recorded as missing,
# never silently skipped.
# ---------------------------------------------------------------------------
MANIFEST = [
    "prediction2_results.csv",
    "PREDICTION2_METHOD.md",
    "prediction2.py",
    "benchmark_float_vs_exact/RESULTS.txt",
    "benchmark_float_vs_exact/BENCHMARK_NOTES.md",
    "benchmark_float_vs_exact/nfw_benchmark.py",
    "galactic_inputs/JF12_EXACT_NOTES.md",
    "galactic_inputs/jf12_exact.py",
    "galactic_inputs/INPUT_NOTES.md",
    "possum/DATA_NOTES.md",
    "possum/possum_pilot_band1_rm.csv",
    "rubin_lsst/DATA_NOTES.md",
    "TOOLKIT.md",
]

MASK64 = (1 << 64) - 1
ZERO256 = "00" * 32


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def canon(obj):
    return json.dumps(obj, sort_keys=True, separators=(",", ":")).encode("utf-8")


def entry_hash(entry):
    body = {k: v for k, v in entry.items() if k != "entry_hash"}
    return hashlib.sha256(canon(body)).hexdigest()


# ---------------------------------------------------------------------------
# COURTROOM LAYER
# ---------------------------------------------------------------------------
def build_ledger(epoch):
    entries = []
    missing = []
    genesis = {
        "index": 0,
        "path": "GENESIS",
        "bytes": 0,
        "sha256_hex": ZERO256,
        "sha256_int": "0",
        "prev": ZERO256,
        "epoch": epoch,
        "note": "genesis of the append-only chain; history is never rewritten",
    }
    genesis["entry_hash"] = entry_hash(genesis)
    entries.append(genesis)
    for rel in MANIFEST:
        full = os.path.join(BASE, rel)
        if not os.path.isfile(full):
            missing.append(rel)
            continue
        digest = sha256_file(full)
        size = os.path.getsize(full)
        e = {
            "index": len(entries),
            "path": rel,
            "bytes": size,
            "sha256_hex": digest,
            "sha256_int": str(int(digest, 16)),
            "prev": entries[-1]["entry_hash"],
            "epoch": epoch,
        }
        e["entry_hash"] = entry_hash(e)
        entries.append(e)
    ledger = {
        "seal": "DEQGT courtroom ledger",
        "version": 1,
        "epoch": epoch,
        "entries": entries,
        "missing": missing,
    }
    return ledger


def verify_ledger(ledger):
    """Recompute every link. Returns (per_file_results, chain_ok)."""
    results = []
    entries = ledger["entries"]
    chain_ok = True
    # genesis self-consistency
    if entries[0]["entry_hash"] != entry_hash(entries[0]):
        chain_ok = False
    for e in entries[1:]:
        full = os.path.join(BASE, e["path"])
        ok = True
        reasons = []
        if not os.path.isfile(full):
            ok = False
            reasons.append("file absent")
        else:
            if os.path.getsize(full) != e["bytes"]:
                ok = False
                reasons.append("byte size differs")
            if sha256_file(full) != e["sha256_hex"]:
                ok = False
                reasons.append("SHA-256 differs")
        prev_e = entries[e["index"] - 1]
        if e["prev"] != prev_e["entry_hash"]:
            ok = False
            reasons.append("chain link broken")
        if e["entry_hash"] != entry_hash(e):
            ok = False
            reasons.append("entry hash mismatch")
        if not ok:
            chain_ok = False
        results.append({"path": e["path"], "verdict": "PASS" if ok else "FAIL",
                        "reasons": reasons})
    return results, chain_ok


# ---------------------------------------------------------------------------
# MUSEUM LAYER -- Delta-512 clean-room bijective fold
#
# 40-tick Janus cycle of Feistel rounds over eight 64-bit words.
# Feistel structure is bijective by construction for ANY round function,
# so the fold is a permutation of the 512-bit block space: no collisions
# are possible, and the exact inverse exists by running the ticks backward.
# Round function and all mixing use only integer ops on 64-bit words:
# add mod 2^64, xor, rotate -- the Toffoli-universal reversible-logic set.
# ---------------------------------------------------------------------------
def rotl64(x, n):
    n %= 64
    return ((x << n) | (x >> (64 - n))) & MASK64 if n else x & MASK64


def round_constants():
    """Twenty 64-bit round constants from the 355:113 canon, stated:

    c_i = floor(355 * 10^(16*i) / 113) mod 2^64, i = 1..20.
    Deterministic, integer-only, canon-derived. No other entropy source.
    """
    return [((355 * pow(10, 16 * i)) // 113) & MASK64 for i in range(1, 21)]


def feistel_f(r, c):
    """Round function on four 64-bit words. Integer ops only."""
    r0, r1, r2, r3 = r
    t0 = rotl64((r0 + c) & MASK64, 13)
    t1 = rotl64((r1 + t0) & MASK64, 29)
    t2 = rotl64((r2 + t1) & MASK64, 7)
    t3 = rotl64((r3 + t2) & MASK64, 41)
    return [t0, t1, t2, t3]


def feistel_forward(state, c):
    L, R = state[0:4], state[4:8]
    f = feistel_f(R, c)
    return R + [(L[i] ^ f[i]) & MASK64 for i in range(4)]


def feistel_inverse(state, c):
    Lp, Rp = state[0:4], state[4:8]
    R = Lp
    f = feistel_f(R, c)
    L = [(Rp[i] ^ f[i]) & MASK64 for i in range(4)]
    return L + R


def const_for_tick(t, consts):
    """Janus schedule: ticks 1..20 use c_1..c_20 (forward),
    ticks 21..40 mirror c_20..c_1."""
    if t <= 20:
        return consts[t - 1], t, "forward"
    return consts[40 - t], 41 - t, "mirror"


def delta512_fold(state, consts, log=None):
    """Fold 8 words through the 40-tick Janus cycle."""
    s = list(state)
    for t in range(1, 41):
        c, ci, direction = const_for_tick(t, consts)
        s = feistel_forward(s, c)
        if log is not None:
            log.append({"tick": t, "direction": direction,
                        "const_index": ci, "const": c, "words": list(s)})
    return s


def delta512_unfold(state, consts):
    """Exact inverse: run the ticks backward."""
    s = list(state)
    for t in range(40, 0, -1):
        c, _, _ = const_for_tick(t, consts)
        s = feistel_inverse(s, c)
    return s


def int_to_words(n, count):
    words = []
    for _ in range(count):
        words.append(n & MASK64)
        n >>= 64
    return words[::-1]


def words_to_int(words):
    n = 0
    for w in words:
        n = (n << 64) | (w & MASK64)
    return n


# ---------------------------------------------------------------------------
# Seal driver
# ---------------------------------------------------------------------------
def ratio_str(num, den):
    return "%d:%d" % (num, den)


def main():
    os.makedirs(SEAL_DIR, exist_ok=True)
    mode = sys.argv[1] if len(sys.argv) > 1 else "seal"

    ledger_path = os.path.join(SEAL_DIR, "courtroom_ledger.json")

    if mode == "verify":
        with open(ledger_path) as f:
            ledger = json.load(f)
        results, chain_ok = verify_ledger(ledger)
        for r in results:
            extra = (" (" + ", ".join(r["reasons"]) + ")") if r["reasons"] else ""
            print("%s %s%s" % (r["verdict"], r["path"], extra))
        print("CHAIN " + ("PASS" if chain_ok else "FAIL"))
        sys.exit(0 if chain_ok else 1)

    # ---- seal mode ----
    epoch = int(time.time())
    ledger = build_ledger(epoch)
    with open(ledger_path, "w") as f:
        json.dump(ledger, f, indent=2, sort_keys=True)

    entries = ledger["entries"]
    files = entries[1:]
    file_count = len(files)
    total_bytes = sum(e["bytes"] for e in files)
    chain_head_hex = entries[-1]["entry_hash"]
    chain_head_int = int(chain_head_hex, 16)

    # Seal block: 512 bits = chain head (256) + metadata (256), all integers.
    # w4 = file count, w5 = total bytes, w6 = epoch, w7 = domain tag.
    domain_tag = int.from_bytes(b"DEQGT512", "big")  # stated ASCII tag
    seal_words = (int_to_words(chain_head_int, 4)
                  + [file_count, total_bytes, epoch, domain_tag])
    assert len(seal_words) == 8

    consts = round_constants()
    tick_log = []
    digest_words = delta512_fold(seal_words, consts, log=tick_log)
    with open(os.path.join(SEAL_DIR, "janus_tick_log.json"), "w") as f:
        json.dump(tick_log, f, indent=2)

    # ---- reversibility demonstration: unfold and compare exactly ----
    recovered = delta512_unfold(digest_words, consts)
    unfold_ok = recovered == seal_words
    unfold_ratio = ratio_str(1, 1) if unfold_ok else ratio_str(0, 1)

    # extra self-tests on fixed vectors (not part of the seal, guards the code)
    self_tests = []
    for vec in ([0] * 8,
                [1, 2, 3, 4, 5, 6, 7, 8],
                [MASK64] * 8):
        self_tests.append(delta512_unfold(delta512_fold(vec, consts),
                                          consts) == vec)

    digest_int = words_to_int(digest_words)
    digest_hex = "%0128x" % digest_int

    with open(os.path.join(SEAL_DIR, "delta512_digest.txt"), "w") as f:
        f.write("delta512_digest_int=%d\n" % digest_int)
        f.write("delta512_digest_hex=%s\n" % digest_hex)
        f.write("unfold_equality=%s\n" % unfold_ratio)

    # ---- certificate ----
    lines = []
    A = lines.append
    A("# Seal Certificate -- DEQGT day's-work seal")
    A("")
    A("Two layers. Integers and ratios only. No decimals in this document.")
    A("")
    A("## 1. What was sealed (manifest)")
    A("")
    A("Thirteen evidence files from 2026-10-05 (prediction pipeline, float")
    A("benchmark, exact JF12 port, staged data notes, toolkit index):")
    A("")
    for e in files:
        A("- %s | bytes %d | sha256 %s" % (e["path"], e["bytes"],
                                           e["sha256_hex"]))
    if ledger["missing"]:
        A("")
        A("Missing (recorded, not silently skipped):")
        for m in ledger["missing"]:
            A("- %s" % m)
    A("")
    A("Totals: files %d, bytes %d, ledger entries %d (genesis + files)."
      % (file_count, total_bytes, len(entries)))
    A("Seal epoch (integer unix time): %d." % epoch)
    A("")
    A("## 2. Courtroom layer -- SHA-256 append-only chain")
    A("")
    A("Each file's SHA-256 is chained: entry i commits to entry i-1's hash,")
    A("starting from a fixed genesis entry. The chain head is")
    A("`%s`." % chain_head_hex)
    A("")
    A("What SHA-256 proves: tamper evidence. Any changed byte in any sealed")
    A("file breaks that file's hash, its entry hash, and every later link.")
    A("Re-running `python3 seal.py verify` recomputes the whole chain and")
    A("reports PASS or FAIL per file.")
    A("")
    A("What SHA-256 does NOT prove: the scientific correctness of the sealed")
    A("work, authorship beyond the bytes on disk, or anything about files")
    A("outside the manifest. Tamper evidence is not truth evidence; the")
    A("peer-review boundary still applies to every sealed claim.")
    A("")
    A("## 3. Museum layer -- Delta-512 reversible fold (clean-room)")
    A("")
    A("The 512-bit seal block = chain head (256 bits) + metadata (file")
    A("count %d, total bytes %d, epoch %d, domain tag DEQGT512 -- 256 bits)," % (
        file_count, total_bytes, epoch))
    A("all as integers, was folded by a 40-tick Janus cycle of Feistel rounds")
    A("over eight 64-bit words. Feistel structure is bijective by construction")
    A("for any round function, so the fold is a permutation of the 512-bit")
    A("block space: no collisions are possible and the exact inverse exists.")
    A("Ticks 1..20 run forward with constants c_1..c_20; ticks 21..40 mirror")
    A("c_20..c_1. Every tick (number, direction, constant, word state) is")
    A("logged in janus_tick_log.json -- forty ticks, all auditable.")
    A("")
    A("Delta-512 digest (integer):")
    A("")
    A("    %d" % digest_int)
    A("")
    A("Delta-512 digest (hex, conventional form):")
    A("")
    A("    %s" % digest_hex)
    A("")
    A("What reversibility proves: the digest unfolds to the exact original")
    A("seal block, bit for bit. Unlike a hash, the fold loses nothing: the")
    A("future can recover the sealed quantities exactly. Proven below, not")
    A("asserted.")
    A("")
    A("## 4. Unfold demonstration")
    A("")
    A("unfold(fold(seal block)) == seal block exactly: %s." % unfold_ratio)
    A("Additional fixed-vector round-trips (zero block, 1..8, all-ones): %s."
      % (ratio_str(sum(1 for t in self_tests if t), len(self_tests))))
    A("Equality is checked by the program and reported here; it is not taken")
    A("on trust.")
    A("")
    A("## 5. Math declarations")
    A("")
    A("- Every operation in the fold is integer: add mod 2^64, xor, rotate.")
    A("  These are the Toffoli-universal reversible-logic ops; each is")
    A("  exactly invertible, which is why the Janus cycle unfolds exactly.")
    A("- Round constants: c_i = floor(355 * 10^(16*i) / 113) mod 2^64 for")
    A("  i = 1..20, derived from the 355:113 canon. Deterministic,")
    A("  integer-only, no other entropy source.")
    A("- Bijectivity argument: one Feistel round maps (L,R) to (R, L xor F(R,c))")
    A("  and inverts as R = L', L = R' xor F(L',c) for any F. Forty such")
    A("  rounds compose to a permutation; running them backward is the exact")
    A("  inverse. This is arithmetic, not assumption.")
    A("- Bounds stated: SHA-256 is preimage/collision resistant by the")
    A("  standard assumption (labeled as assumption, not proof); the fold")
    A("  itself carries no approximation -- it is exact integer arithmetic.")
    A("- The Delta-512 construction is clean-room from the absorbed")
    A("  architecture (bijective fold, Janus ledger, 40-tick cycle); it makes")
    A("  no byte-claim about the original source images.")
    A("- Hex digests are conventional for SHA-256; integer forms sit alongside.")
    A("  No decimals appear in this certificate or in any seal artifact.")
    A("")
    A("## 6. Ethics declarations")
    A("")
    A("- Append-only ledger: history is never rewritten. New facts arrive as")
    A("  new entries; a changed file fails verification instead of quietly")
    A("  replacing the old record.")
    A("- No silent rounding: every approximation in the day's work is a stated")
    A("  bound (pi enclosure, series truncation, quantization); the seal")
    A("  itself adds no approximation at all.")
    A("- Reversible: the museum layer unfolds to the exact original seal")
    A("  block. The future inherits the evidence intact, not a lossy summary.")
    A("- Auditable: every file hashed, every chain link checkable, every one")
    A("  of the forty Janus ticks logged with its full word state.")
    A("- Math and ethics stay in their own labeled sections: the chain proves")
    A("  integrity, the declarations state conduct. Neither is presented as")
    A("  the other.")
    A("")
    A("## 7. Honest gaps")
    A("")
    A("- SHA-256 security rests on the standard hardness assumption; a break")
    A("  in SHA-256 would weaken the courtroom layer but cannot corrupt the")
    A("  museum layer's reversibility, which is pure arithmetic.")
    A("- The seal covers the manifest files as they stood at the seal epoch;")
    A("  files created later need a new seal entry, not an edit to this one.")
    A("- Verify mode checks integrity against the recorded hashes; it cannot")
    A("  detect a file that was altered before sealing.")
    A("")
    with open(os.path.join(SEAL_DIR, "SEAL_CERTIFICATE.md"), "w") as f:
        f.write("\n".join(lines) + "\n")

    print("sealed files: %d" % file_count)
    print("total bytes: %d" % total_bytes)
    print("chain head: %s" % chain_head_hex)
    print("delta512 digest (int): %d" % digest_int)
    print("unfold equality: %s" % unfold_ratio)
    print("missing: %s" % (", ".join(ledger["missing"]) if ledger["missing"] else "none"))


if __name__ == "__main__":
    main()
