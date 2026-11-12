#!/usr/bin/env python3
"""
SHA-256 Merkle root over a named file set -- the set anchor.

RULE, stated on the face (no other rule is used anywhere in this package):
  - Leaf of a file      = SHA-256 of the file's raw bytes.
  - Leaf order          = the order the paths are given on the command line
                          (callers pass them sorted; the tool prints the
                          order it used).
  - Parent of two nodes = SHA-256 of the concatenation of the two child
                          digests, left digest first, as raw bytes
                          (32 bytes + 32 bytes = 64 bytes in).
  - Odd leaf            = when a level holds an odd count of nodes, the
                          last node is PROMOTED UNCHANGED to the next
                          level. It is never duplicated and never hashed
                          with itself.
  - A single leaf       = the root is that leaf.
  - An empty set        = refused (exit 2). A root over nothing anchors
                          nothing.

WHAT THE ROOT PROVES, fenced exactly: set membership of retained bytes
at that state -- a file whose leaf and sibling path recompute this root
was in the set, byte for byte, when the root was taken.
WHAT IT DOES NOT PROVE: that the set is whole (completeness is counted
separately, by the manifest count, never by the root), and it does not
replace the append-only SHA-256 chain of seal/seal_entry.py, which
proves ORDER. Root = set anchor. Chain = history.

Usage:
  python3 merkle_root.py <file1> <file2> ...        print the root
  python3 merkle_root.py --proof <target> <file1> <file2> ...
      print target's leaf and its sibling path, then recompute the root
      from the proof alone and print the verification verdict.

Stdlib only. Integers and ratios only in verdicts.
"""
import hashlib
import sys


def leaf_of(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.digest()


def parent(left, right):
    return hashlib.sha256(left + right).digest()


def root_of(leaves):
    level = list(leaves)
    while len(level) > 1:
        nxt = []
        for i in range(0, len(level) - 1, 2):
            nxt.append(parent(level[i], level[i + 1]))
        if len(level) % 2 == 1:
            nxt.append(level[-1])  # odd leaf promoted unchanged
        level = nxt
    return level[0]


def proof_for(leaves, index):
    """Sibling path for leaves[index]: list of (side, digest) from the
    leaf level upward. side 'L' means the sibling sits on the left,
    'R' on the right; 'P' marks a level where this node was the odd
    leaf and was promoted unchanged (no sibling at that level)."""
    path = []
    level = list(leaves)
    idx = index
    while len(level) > 1:
        if idx % 2 == 1:
            path.append(("L", level[idx - 1]))
        elif idx + 1 < len(level):
            path.append(("R", level[idx + 1]))
        else:
            path.append(("P", None))
        nxt = []
        for i in range(0, len(level) - 1, 2):
            nxt.append(parent(level[i], level[i + 1]))
        if len(level) % 2 == 1:
            nxt.append(level[-1])
        idx //= 2
        level = nxt
    return path


def root_from_proof(leaf, path):
    node = leaf
    for side, sib in path:
        if side == "L":
            node = parent(sib, node)
        elif side == "R":
            node = parent(node, sib)
        # 'P': promoted unchanged -- the node carries up as it stands
    return node


def main():
    args = sys.argv[1:]
    proof_target = None
    if args and args[0] == "--proof":
        if len(args) < 3:
            print("usage: merkle_root.py --proof <target> <file1> ...")
            return 2
        proof_target = args[1]
        args = args[2:]
    if not args:
        print("refused: empty file set anchors nothing")
        return 2
    leaves = [leaf_of(p) for p in args]
    root = root_of(leaves)
    print("files: %d" % len(args))
    print("merkle root (sha256 hex): %s" % root.hex())
    if proof_target is not None:
        if proof_target not in args:
            print("proof refused: target is not in the named set")
            return 2
        idx = args.index(proof_target)
        leaf = leaves[idx]
        path = proof_for(leaves, idx)
        print("proof target: %s (leaf index %d)" % (proof_target, idx))
        print("leaf (sha256 hex): %s" % leaf.hex())
        for lvl, (side, sib) in enumerate(path):
            if side == "P":
                print("  level %d: promoted unchanged (odd leaf)" % lvl)
            else:
                print("  level %d: sibling on %s: %s" % (lvl, side, sib.hex()))
        recomputed = root_from_proof(leaf, path)
        ok = recomputed == root
        print("root recomputed from proof: %s" % recomputed.hex())
        print("membership verdict: %s (residual %s)"
              % ("PASS" if ok else "FAIL", "0:1" if ok else "1:1"))
        return 0 if ok else 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
