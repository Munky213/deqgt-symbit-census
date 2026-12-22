"""DEQGT exact-integer core — standard library only.

Author: Simmons, Hans Lee. Package: DEQGT Benchmark Handoff, 2026-12-02.

CORRECTED REVISION, 2026-12-21 (desk fix pass on the Codex JOSS
preflight, check 1). This file is a new revision beside the original
deqgt_core.py (SHA-256
0226d73748a04475828303fa02cc8e9770ca7a607ddc1f5ac50ab1b3caff30aa,
which stands unmodified in the handoff package and embedded in
DEQGT_BENCHMARK_HANDOFF.md). The single correction is at Gate 1:
encode_decimal canonicalizes by stripping trailing zeros, so the
source spelling was lost before the record was made — the input
"0.500" encoded to (5, 1) and decoded to "0.5", a literal return of
8:9 across the nine Suite A fixtures. The correction adds the
capture seat (capture_decimal / decode_capture below): the source
spelling, the raw pair, and the scale are preserved BEFORE
canonicalization, exactly as the native capture path
(deqgt_symbit.exact.ExactRatio, bridge.Capture) already retains
them. encode_decimal and decode_decimal are unchanged, so every
existing fixture and expected output stands.

Every value on the exact path is an int or a fractions.Fraction.
No float is constructed anywhere in this module except inside the one
named exhibit function, which exists to measure the float path's loss.
"""
import hashlib
import json
from fractions import Fraction

# ---------------------------------------------------------------------------
# Gate 1 — exact input capture: a decimal string becomes the pair (n, s)
# meaning n / 10**s, captured digit by digit. No float is ever formed.
# ---------------------------------------------------------------------------

def encode_decimal(text):
    """'9' tenths specimen: the string of nine tenths -> (9, 1);
    the string of nine hundredths -> (9, 2). The pair keeps the two
    distinct, which the float path does not."""
    if not isinstance(text, str):
        raise TypeError("capture takes text only")
    t = text.strip()
    neg = False
    if t.startswith("-"):
        neg = True
        t = t[1:]
    if t.count(".") > 1:
        raise ValueError("not a decimal string")
    if "." in t:
        whole, frac = t.split(".")
    else:
        whole, frac = t, ""
    if whole == "":
        whole = "0"
    digits = whole + frac
    if not digits.isdigit():
        raise ValueError("not a decimal string")
    n = int(digits)
    s = len(frac)
    # canonical form: strip trailing zeros of the digit string by
    # reducing the pair while the last digit is zero and s > 0
    while s > 0 and n % 10 == 0:
        n //= 10
        s -= 1
    if neg:
        n = -n
    return (n, s)


def decode_decimal(pair):
    """Exact inverse of encode_decimal: the pair returns its string."""
    n, s = pair
    neg = n < 0
    digits = str(abs(n))
    if s == 0:
        out = digits
    else:
        digits = digits.rjust(s + 1, "0")
        out = digits[:-s] + "." + digits[-s:]
    return ("-" if neg else "") + out


def _raw_pair(text):
    """The pair exactly as spelled, BEFORE canonicalization: the digit
    string and the scale as written, trailing zeros retained."""
    if not isinstance(text, str):
        raise TypeError("capture takes text only")
    t = text.strip()
    neg = False
    if t.startswith("-"):
        neg = True
        t = t[1:]
    if t.count(".") > 1:
        raise ValueError("not a decimal string")
    if "." in t:
        whole, frac = t.split(".")
    else:
        whole, frac = t, ""
    if whole == "":
        whole = "0"
    digits = whole + frac
    if not digits.isdigit():
        raise ValueError("not a decimal string")
    n = int(digits)
    if neg:
        n = -n
    return (n, len(frac))


def capture_decimal(text):
    """Gate 1 capture seat (correction of 2026-12-21).

    Returns a record carrying all three seats of the input, taken
    before any canonicalization:

        text           the source spelling, verbatim
        raw_pair       (n, s) exactly as spelled — trailing zeros and
                       the declared scale retained
        canonical_pair encode_decimal(text), the canonical pair the
                       arithmetic paths consume

    decode_decimal(raw_pair) returns the source spelling literally;
    pair_to_fraction(raw_pair) == pair_to_fraction(canonical_pair)
    always — the value never moves, only the spelling is preserved.
    Two spellings of one value ("0.125" and "0.1250") stay distinct
    at the raw seat: (125, 3) against (1250, 4).
    """
    raw = _raw_pair(text)
    return {
        "text": text,
        "raw_pair": raw,
        "canonical_pair": encode_decimal(text),
    }


def decode_capture(record):
    """The literal source spelling from a capture_decimal record."""
    return decode_decimal(record["raw_pair"])


def pair_to_fraction(pair):
    n, s = pair
    return Fraction(n, 10 ** s)


# ---------------------------------------------------------------------------
# Gate 2 — canonical serialization. Integers at full width; non-integer
# numbers are REFUSED at intake, never rounded into the record.
# Records are built from: None, bool, str, int, list, dict (str keys),
# and Fraction (carried as its exact ratio text "N:D").
# ---------------------------------------------------------------------------

def canonical_bytes(value):
    if value is None:
        return b"null"
    if value is True:
        return b"true"
    if value is False:
        return b"false"
    if isinstance(value, float):
        raise TypeError(
            "serialization refusal: a float has no encoding here; "
            "stage the value as an int, a Fraction, or an (n, s) pair")
    if isinstance(value, int):
        return str(value).encode("ascii")
    if isinstance(value, Fraction):
        text = "%d:%d" % (value.numerator, value.denominator)
        return json.dumps(text).encode("ascii")
    if isinstance(value, str):
        return json.dumps(value, ensure_ascii=True,
                          separators=(",", ":")).encode("ascii")
    if isinstance(value, (list, tuple)):
        return b"[" + b",".join(canonical_bytes(v) for v in value) + b"]"
    if isinstance(value, dict):
        parts = []
        for key in sorted(value.keys()):
            if not isinstance(key, str):
                raise TypeError("record keys are strings")
            parts.append(json.dumps(key).encode("ascii") + b":" +
                         canonical_bytes(value[key]))
        return b"{" + b",".join(parts) + b"}"
    raise TypeError("no canonical encoding for %r" % type(value))


def record_digest(value):
    return hashlib.sha256(canonical_bytes(value)).hexdigest()


# ---------------------------------------------------------------------------
# Bareiss fraction-free elimination: determinant and inverse over Z.
# Every division in the algorithm is exact; a non-exact division is a
# defect and raises.
# ---------------------------------------------------------------------------

def bareiss_det(matrix):
    n = len(matrix)
    a = [row[:] for row in matrix]
    sign = 1
    prev = 1
    for k in range(n - 1):
        if a[k][k] == 0:
            pivot = None
            for i in range(k + 1, n):
                if a[i][k] != 0:
                    pivot = i
                    break
            if pivot is None:
                return 0
            a[k], a[pivot] = a[pivot], a[k]
            sign = -sign
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                num = a[i][j] * a[k][k] - a[i][k] * a[k][j]
                if num % prev != 0:
                    raise ArithmeticError("Bareiss division not exact")
                a[i][j] = num // prev
            a[i][k] = 0
        prev = a[k][k]
        if prev == 0:
            return 0
    return sign * a[n - 1][n - 1]


def bareiss_inverse(matrix):
    """Inverse over the rationals via the adjugate: every entry is a
    Bareiss determinant of a minor, divided by the Bareiss determinant
    of the whole. Returned as a matrix of Fractions. The caller checks
    A * Ainv == I exactly."""
    n = len(matrix)
    d = bareiss_det(matrix)
    if d == 0:
        raise ArithmeticError("singular matrix has no inverse")
    if n == 1:
        return [[Fraction(1, d)]]
    inv = []
    for i in range(n):
        row = []
        for j in range(n):
            minor = [[matrix[r][c] for c in range(n) if c != i]
                     for r in range(n) if r != j]
            cofactor = bareiss_det(minor)
            if (i + j) % 2 == 1:
                cofactor = -cofactor
            row.append(Fraction(cofactor, d))
        inv.append(row)
    return inv


def mat_mult(a, b):
    n, m, p = len(a), len(b), len(b[0])
    return [[sum(a[i][k] * b[k][j] for k in range(m))
             for j in range(p)] for i in range(n)]


def mat_vec(a, v):
    return [sum(a[i][k] * v[k] for k in range(len(v))) for i in range(len(a))]


def transpose(a):
    return [[a[j][i] for j in range(len(a))] for i in range(len(a[0]))]


# ---------------------------------------------------------------------------
# Gate 3 — symplectic seat. Omega in block form [[0, I], [-I, 0]];
# a transform J is symplectic iff J^T Omega J - Omega is the zero
# matrix, checked entry by entry.
# ---------------------------------------------------------------------------

def omega(dim):
    half = dim // 2
    o = [[0] * dim for _ in range(dim)]
    for i in range(half):
        o[i][half + i] = 1
        o[half + i][i] = -1
    return o


def symplectic_residual(j):
    dim = len(j)
    o = omega(dim)
    prod = mat_mult(mat_mult(transpose(j), o), j)
    return [[prod[i][k] - o[i][k] for k in range(dim)] for i in range(dim)]


def shear(dim, k):
    """The Janus shear on Z^dim: q -> q + k p, p -> p (upper block)."""
    half = dim // 2
    j = [[1 if i == c else 0 for c in range(dim)] for i in range(dim)]
    for i in range(half):
        j[i][half + i] = k
    return j


def shear_inverse(dim, k):
    return shear(dim, -k)


# ---------------------------------------------------------------------------
# Gate 7 — append-only SHA-256 hash chain. h_0 over the genesis record;
# h_{k+1} = SHA256(h_k || canonical bytes of entry k+1).
# ---------------------------------------------------------------------------

def chain_build(entries):
    h = hashlib.sha256(b"DEQGT-GENESIS").hexdigest()
    chain = [h]
    for e in entries:
        h = hashlib.sha256(
            bytes.fromhex(h) + canonical_bytes(e)).hexdigest()
        chain.append(h)
    return chain


def chain_verify(entries, chain):
    rebuilt = chain_build(entries)
    return rebuilt == list(chain)


# ---------------------------------------------------------------------------
# EXHIBIT ONLY — the float path, measured. This is the one place a float
# is formed in the package: to count what the float dress loses.
# ---------------------------------------------------------------------------

def float_path_loss(value):
    """Bits of an integer that the double path cannot return:
    value - int(float(value)), counted exactly."""
    return value - int(float(value))
