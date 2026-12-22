"""Modular (CRT/RNS) exact determinant lane — the 128 seat made modular.

Hans's ruling, 2026-12-10: "the 128 is modular for ceiling to floor
scaling." A fixed-width monolithic Bareiss run carries a width
ceiling: its pre-division numerators are bounded by products of
Hadamard minor bounds, and past a certified entry bound the ceiling
can no longer be guaranteed inside one machine width. The ceiling is
not a wall; it is a scale. This lane never forms the wide numerator.
It computes the determinant independently modulo a set of 31-bit
primes (one lane per prime), then reconstructs the signed integer by
the Chinese Remainder Theorem. Every product inside a lane is a
product of two residues below the lane prime, hence below 2**62 —
inside one signed 64-bit floor word. Scaling from ceiling to floor
is adding lanes: the channel count is derived per matrix from its
own Hadamard bound, so the dynamic range carried always exceeds
twice the largest determinant the matrix can hold.

Lane discipline (all exact integers, no floats anywhere):
  * lane primes are the largest primes below 2**31, taken in
    descending order, so lane products stay below 2**62;
  * the channel count k is the smallest count whose prime product P
    satisfies P**2 > 4 * H2, where H2 is the exact integer Hadamard
    bound squared, H2 = prod_i (sum_j a_ij**2) >= det(M)**2 — so
    P > 2*|det| and the signed reconstruction is unique;
  * reconstruction is Garner/CRT over the lane residues, mapped to
    the symmetric range (-P/2, P/2].

Verification seat: det_modular is checked against the desk's
monolithic arbitrary-precision Bareiss (fixed_python_reference) and
against recorded fixture determinants in test_modular_bareiss.py.
Residual required: 0:1 on every case.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from fixed_python_reference import bareiss_determinant as bareiss_bigint

LANE_BITS = 31
LANE_CEILING = 1 << LANE_BITS  # residues live below 2**31; products below 2**62


def _is_prime(n):
    """Deterministic Miller-Rabin for n < 2**32 (bases 2, 7, 61)."""
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29):
        if n % p == 0:
            return n == p
    d = n - 1
    r = 0
    while d % 2 == 0:
        d //= 2
        r += 1
    for a in (2, 7, 61):
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(r - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def lane_primes(count):
    """The `count` largest primes below 2**31, descending."""
    primes = []
    cand = LANE_CEILING - 1
    while len(primes) < count:
        if _is_prime(cand):
            primes.append(cand)
        cand -= 1 if cand % 2 == 0 else 2
        if cand % 2 == 0:
            cand -= 1
    return primes


def hadamard_bound_sq(M):
    """Exact integer H2 = prod_i (sum_j a_ij**2) >= det(M)**2."""
    h2 = 1
    for row in M:
        s = 0
        for a in row:
            s += a * a
        h2 *= s
    return h2


def channels_required(M, max_channels=64):
    """Smallest channel count whose prime product P has P**2 > 4*H2.

    Returns (count, product, h2). The ratio product : (2*|det| bound)
    is the dynamic-range headroom the lane carries over the largest
    determinant this matrix can hold.
    """
    h2 = hadamard_bound_sq(M)
    target = 4 * h2
    primes = lane_primes(max_channels)
    product = 1
    for k, p in enumerate(primes, start=1):
        product *= p
        if product * product > target:
            return k, product, h2
    raise ValueError("channel ceiling exceeded")


def det_mod_prime(M, p):
    """Determinant of M over GF(p) by exact modular Gaussian elimination."""
    n = len(M)
    A = [[a % p for a in row] for row in M]
    det = 1
    for k in range(n):
        piv = None
        for i in range(k, n):
            if A[i][k] % p != 0:
                piv = i
                break
        if piv is None:
            return 0
        if piv != k:
            A[k], A[piv] = A[piv], A[k]
            det = -det
        pivot = A[k][k] % p
        det = det * pivot % p
        inv = pow(pivot, -1, p)
        for i in range(k + 1, n):
            f = A[i][k] * inv % p
            if f:
                for j in range(k, n):
                    A[i][j] = (A[i][j] - f * A[k][j]) % p
    return det % p


def crt_signed(residues, primes):
    """Garner reconstruction into the symmetric range (-P/2, P/2]."""
    # Mixed-radix (Garner) form.
    v = []
    for i, ri in enumerate(residues):
        x = ri
        for j in range(i):
            x = (x - v[j]) * pow(primes[j], -1, primes[i]) % primes[i]
        v.append(x)
    # Evaluate the mixed-radix form.
    total = 0
    mult = 1
    product = 1
    for i, vi in enumerate(v):
        total += vi * mult
        mult *= primes[i]
        product *= primes[i]
    if total * 2 > product:
        total -= product
    return total


def det_modular(M):
    """Exact determinant via the modular lane. Returns (det, channels, product, h2)."""
    n = len(M)
    if n == 0:
        return 1, 0, 1, 1
    k, product, h2 = channels_required(M)
    primes = lane_primes(k)
    residues = [det_mod_prime(M, p) for p in primes]
    det = crt_signed(residues, primes)
    return det, k, product, h2


def det_modular_checked(M):
    """Modular determinant with the round trip against monolithic Bareiss.

    Raises AssertionError unless the residual is exactly 0:1.
    """
    det, k, product, h2 = det_modular(M)
    want = bareiss_bigint([row[:] for row in M])
    if det - want != 0:
        raise AssertionError(f"modular/monolithic residual {det - want} != 0")
    return det, k, product, h2


if __name__ == "__main__":
    Q = [[1, 1], [1, 0]]
    print("det_modular(Q) =", det_modular_checked(Q))
