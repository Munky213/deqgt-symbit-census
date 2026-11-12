#!/usr/bin/env python3
"""
Append-only two-layer seal for a named set of files.

Standing rule (Hans, 2026-10-05): every evidence/result artifact is sealed
with BOTH layers -- SHA-256 courtroom chain + Delta-512 reversible fold.
New seals are new entries under seal/entries/<name>/. The original day-seal
in seal/ is never modified.

Usage: python3 seal_entry.py <name> <file1> <file2> ...
       paths are relative to ~/workspace/deqgt
       python3 seal_entry.py <name> --verify
Stdlib only. Integers and ratios only in outputs -- no decimals.
"""
import sys, os, json, time

sys.path.insert(0, os.path.expanduser("~/workspace/deqgt/seal"))
import seal as S

BASE = os.path.expanduser("~/workspace/deqgt")
ENTRIES = os.path.join(BASE, "seal", "entries")
ZERO256 = "00" * 32


def build_ledger(manifest, epoch):
    entries, missing = [], []
    genesis = {
        "index": 0, "path": "GENESIS", "bytes": 0,
        "sha256_hex": ZERO256, "sha256_int": "0", "prev": ZERO256,
        "epoch": epoch,
        "note": "genesis of this append-only entry; history is never rewritten",
    }
    genesis["entry_hash"] = S.entry_hash(genesis)
    entries.append(genesis)
    for rel in manifest:
        full = os.path.join(BASE, rel)
        if not os.path.isfile(full):
            missing.append(rel)
            continue
        digest = S.sha256_file(full)
        e = {
            "index": len(entries), "path": rel,
            "bytes": os.path.getsize(full),
            "sha256_hex": digest, "sha256_int": str(int(digest, 16)),
            "prev": entries[-1]["entry_hash"], "epoch": epoch,
        }
        e["entry_hash"] = S.entry_hash(e)
        entries.append(e)
    return {"seal": "DEQGT courtroom ledger entry", "version": 1,
            "epoch": epoch, "entries": entries, "missing": missing}


def verify_ledger(ledger):
    results, chain_ok = [], True
    entries = ledger["entries"]
    if entries[0]["entry_hash"] != S.entry_hash(entries[0]):
        chain_ok = False
    for e in entries[1:]:
        full = os.path.join(BASE, e["path"])
        ok, reasons = True, []
        if not os.path.isfile(full):
            ok = False; reasons.append("file absent")
        else:
            if os.path.getsize(full) != e["bytes"]:
                ok = False; reasons.append("byte size differs")
            if S.sha256_file(full) != e["sha256_hex"]:
                ok = False; reasons.append("SHA-256 differs")
        if e["prev"] != entries[e["index"] - 1]["entry_hash"]:
            ok = False; reasons.append("chain link broken")
        if e["entry_hash"] != S.entry_hash(e):
            ok = False; reasons.append("entry hash mismatch")
        if not ok:
            chain_ok = False
        results.append({"path": e["path"],
                        "verdict": "PASS" if ok else "FAIL", "reasons": reasons})
    return results, chain_ok


def seal_set(name, manifest, note):
    outdir = os.path.join(ENTRIES, name)
    os.makedirs(outdir, exist_ok=True)
    epoch = int(time.time())
    ledger = build_ledger(manifest, epoch)
    with open(os.path.join(outdir, "courtroom_ledger.json"), "w") as f:
        json.dump(ledger, f, indent=2, sort_keys=True)

    entries = ledger["entries"]
    files = entries[1:]
    chain_head_hex = entries[-1]["entry_hash"]
    chain_head_int = int(chain_head_hex, 16)
    file_count = len(files)
    total_bytes = sum(e["bytes"] for e in files)
    domain_tag = int.from_bytes(b"DEQGT512", "big")
    seal_words = (S.int_to_words(chain_head_int, 4)
                  + [file_count, total_bytes, epoch, domain_tag])
    assert len(seal_words) == 8

    consts = S.round_constants()
    tick_log = []
    digest_words = S.delta512_fold(seal_words, consts, log=tick_log)
    with open(os.path.join(outdir, "janus_tick_log.json"), "w") as f:
        json.dump(tick_log, f, indent=2)

    recovered = S.delta512_unfold(digest_words, consts)
    unfold_ok = recovered == seal_words
    unfold_ratio = "1:1" if unfold_ok else "0:1"
    self_tests = [S.delta512_unfold(S.delta512_fold(v, consts), consts) == v
                  for v in ([0] * 8, [1, 2, 3, 4, 5, 6, 7, 8],
                             [S.MASK64] * 8)]
    digest_int = S.words_to_int(digest_words)
    digest_hex = "%0128x" % digest_int
    with open(os.path.join(outdir, "delta512_digest.txt"), "w") as f:
        f.write("delta512_digest_int=%d\n" % digest_int)
        f.write("delta512_digest_hex=%s\n" % digest_hex)
        f.write("unfold_equality=%s\n" % unfold_ratio)

    L = []
    A = L.append
    A("# Seal Certificate -- entry: %s" % name)
    A("")
    A("Two layers. Integers and ratios only. No decimals in this document.")
    A("Append-only entry; the original day-seal is untouched.")
    A("")
    A("## Note")
    A("")
    A(note)
    A("")
    A("## 1. Manifest (%d files, %d bytes, epoch %d)"
      % (file_count, total_bytes, epoch))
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
    A("## 2. Courtroom layer -- SHA-256 append-only chain")
    A("")
    A("Each file's SHA-256 is chained to the previous entry's hash from a")
    A("fixed genesis. Chain head: `%s`." % chain_head_hex)
    A("Tamper evidence only -- not truth evidence; the peer-review boundary")
    A("still applies to every sealed claim.")
    A("")
    A("## 3. Museum layer -- Delta-512 reversible fold (clean-room)")
    A("")
    A("Seal block = chain head (256 bits) + metadata (file count %d, total"
      % file_count)
    A("bytes %d, epoch %d, domain tag DEQGT512 -- 256 bits), folded by the" % (
        total_bytes, epoch))
    A("40-tick Janus cycle (Feistel, bijective by construction; ticks 1..20")
    A("forward with c_1..c_20 from the 355:113 canon, ticks 21..40 mirror).")
    A("Every tick logged in janus_tick_log.json.")
    A("")
    A("Delta-512 digest (integer):")
    A("")
    A("    %d" % digest_int)
    A("")
    A("Delta-512 digest (hex):")
    A("")
    A("    %s" % digest_hex)
    A("")
    A("## 4. Unfold demonstration")
    A("")
    A("unfold(fold(seal block)) == seal block exactly: %s." % unfold_ratio)
    A("Fixed-vector round-trips (zero, 1..8, all-ones): %d:%d."
      % (sum(1 for t in self_tests if t), len(self_tests)))
    A("")
    A("## 5. Declarations")
    A("")
    A("- Append-only: new facts arrive as new entries, never edits.")
    A("- The seal adds no approximation; all ops are exact integer ops")
    A("  (add mod 2^64, xor, rotate -- Toffoli-universal reversible set).")
    A("- Round constants c_i = floor(355 * 10^(16*i) / 113) mod 2^64,")
    A("  i = 1..20, from the 355:113 canon; deterministic, integer-only.")
    A("- The fold is a permutation of the 512-bit block space: no collisions")
    A("  possible, exact inverse by running the forty ticks backward.")
    A("- Hex digests are conventional for SHA-256; integer forms alongside.")
    A("")
    A("## 6. Honest gaps")
    A("")
    A("- SHA-256 rests on the standard hardness assumption (labeled).")
    A("- Verify mode checks integrity against recorded hashes; it cannot")
    A("  detect alteration before sealing.")
    with open(os.path.join(outdir, "SEAL_CERTIFICATE.md"), "w") as f:
        f.write("\n".join(L) + "\n")

    print("entry: %s" % name)
    print("sealed files: %d" % file_count)
    print("total bytes: %d" % total_bytes)
    print("chain head: %s" % chain_head_hex)
    print("delta512 digest (int): %d" % digest_int)
    print("unfold equality: %s" % unfold_ratio)
    print("missing: %s" % (", ".join(ledger["missing"])
                           if ledger["missing"] else "none"))


def main():
    if len(sys.argv) < 3:
        print("usage: seal_entry.py <name> <file...> | seal_entry.py <name> --verify")
        sys.exit(2)
    name = sys.argv[1]
    outdir = os.path.join(ENTRIES, name)
    if sys.argv[2] == "--verify":
        with open(os.path.join(outdir, "courtroom_ledger.json")) as f:
            ledger = json.load(f)
        results, chain_ok = verify_ledger(ledger)
        for r in results:
            extra = (" (" + ", ".join(r["reasons"]) + ")") if r["reasons"] else ""
            print("%s %s%s" % (r["verdict"], r["path"], extra))
        # re-verify delta-512 reversibility from the tick log's final state
        with open(os.path.join(outdir, "janus_tick_log.json")) as f:
            ticks = json.load(f)
        final_words = ticks[-1]["words"]
        consts = S.round_constants()
        rec = S.delta512_unfold(final_words, consts)
        # rebuild expected seal block from ledger
        entries = ledger["entries"]
        head = int(entries[-1]["entry_hash"], 16)
        files = entries[1:]
        expected = (S.int_to_words(head, 4)
                    + [len(files), sum(e["bytes"] for e in files),
                       ledger["epoch"], int.from_bytes(b"DEQGT512", "big")])
        ok512 = rec == expected
        print("DELTA512 UNFOLD " + ("PASS" if ok512 else "FAIL"))
        print("CHAIN " + ("PASS" if chain_ok else "FAIL"))
        sys.exit(0 if (chain_ok and ok512) else 1)
    manifest = sys.argv[2:]
    seal_set(name, manifest,
             "Sealed per standing rule 2026-10-05: every artifact gets the "
             "two-layer seal (SHA-256 courtroom chain + Delta-512 reversible "
             "fold), as append-only entries.")


if __name__ == "__main__":
    main()
