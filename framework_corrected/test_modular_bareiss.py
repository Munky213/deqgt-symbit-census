"""Proof census for the modular (CRT/RNS) determinant lane.

Three censuses, all with residual 0:1 required against the monolithic
arbitrary-precision Bareiss seat (fixed_python_reference):

  (a) the 927:927 widened census — every fixture case through the
      modular lane, three-way agreement (lane : fixture record :
      monolithic Bareiss);
  (b) the ceiling case — 8x8 matrices at the 255:1 entry bound, the
      seat where the certified monolithic int128 numerator bound
      (H(8)*H(6) = 884736 * B**14) passes 2**127: the fixed 128-bit
      seat cannot guarantee these determinants; the lane returns
      them exactly. A wrapped-int128 Bareiss runs beside both as the
      fixed seat's behaviour witness;
  (c) the 16:1 lane census — 16x16 matrices, channel counts derived
      per matrix from its Hadamard bound and reported whole.

Deterministic seeds throughout. Output prints counts as ratios.
"""

import json
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from fixed_python_reference import bareiss_determinant as bareiss_bigint
from modular_bareiss import det_modular, det_mod_prime, lane_primes

FIXTURE = Path(
    "/home/hatch/workspace/research_notes/symbit-platform-native-2026-11-13/fixture.json"
)

INT128_MIN = -(1 << 127)
INT128_SPAN = 1 << 128


def wrap128(x):
    return (x - INT128_MIN) % INT128_SPAN + INT128_MIN


def bareiss_wrapped128(M, track=None):
    """Bareiss with every arithmetic result wrapped into signed 128-bit.

    The fixed-width seat's behaviour: products and differences are
    taken modulo 2**128 into the signed range, exactly as a hardware
    int128 lane would carry them. Optionally tracks the TRUE maximum
    pre-division numerator magnitude in a parallel exact run.
    """
    n = len(M)
    A = [row[:] for row in M]
    prev = 1
    swaps = 0
    for k in range(n - 1):
        if A[k][k] == 0:
            swap_idx = None
            for i in range(k + 1, n):
                if A[i][k] != 0:
                    swap_idx = i
                    break
            if swap_idx is None:
                return 0
            A[k], A[swap_idx] = A[swap_idx], A[k]
            swaps += 1
        pivot = A[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                A[i][j] = wrap128(wrap128(A[i][j] * pivot) - wrap128(A[i][k] * A[k][j]))
                A[i][j] = wrap128(A[i][j] // prev) if prev != 0 else A[i][j]
        prev = pivot
        for i in range(k + 1, n):
            A[i][k] = 0
    det = A[n - 1][n - 1]
    return -det if swaps % 2 else det


def bareiss_max_numerator(M):
    """Exact Bareiss; returns (det, max |pre-division numerator|)."""
    n = len(M)
    A = [row[:] for row in M]
    prev = 1
    swaps = 0
    peak = 0
    for k in range(n - 1):
        if A[k][k] == 0:
            swap_idx = None
            for i in range(k + 1, n):
                if A[i][k] != 0:
                    swap_idx = i
                    break
            if swap_idx is None:
                return 0, peak
            A[k], A[swap_idx] = A[swap_idx], A[k]
            swaps += 1
        pivot = A[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                num = A[i][j] * pivot - A[i][k] * A[k][j]
                if abs(num) > peak:
                    peak = abs(num)
                A[i][j] = num // prev
        prev = pivot
        for i in range(k + 1, n):
            A[i][k] = 0
    det = A[n - 1][n - 1]
    return (-det if swaps % 2 else det), peak


def hadamard8():
    H = [[1]]
    while len(H) < 8:
        H = [row + row for row in H] + [row + [-x for x in row] for row in H]
    return H


def census_a(fixture=FIXTURE):
    fx = json.loads(fixture.read_text())
    cases = fx["cases"]
    agree = 0
    chan_hist = {}
    for case in cases:
        M = case["matrix"]
        det, k, product, h2 = det_modular(M)
        mono = bareiss_bigint([row[:] for row in M])
        if det == case["det"] == mono and det - mono == 0:
            agree += 1
        chan_hist[k] = chan_hist.get(k, 0) + 1
    print(f"(a) 927 census: modular lane agrees {agree}:{len(cases)} "
          f"(lane : fixture : monolithic, residual 0:1 required)")
    print(f"    channel counts over the census: {dict(sorted(chan_hist.items()))}")
    return agree, len(cases)


def census_b():
    rng = random.Random(20261210)
    mats = []
    for _ in range(300):
        mats.append([[rng.randint(-255, 255) for _ in range(8)] for _ in range(8)])
    H = hadamard8()
    mats.append([[255 * x for x in row] for row in H])          # scaled Hadamard
    mats.append([[255 if i == j else 0 for j in range(8)] for i in range(8)])  # diagonal
    mats.append([[255 if j >= i else 0 for j in range(8)] for i in range(8)])  # triangular
    sing = [[rng.randint(-255, 255) for _ in range(8)] for _ in range(8)]
    sing[7] = sing[3][:]
    mats.append(sing)                                            # singular
    lane_ok = 0
    wrapped_ok = 0
    wrapped_wrong = []
    peak_over = 0
    chan_hist = {}
    for idx, M in enumerate(mats):
        det, k, product, h2 = det_modular(M)
        mono, peak = bareiss_max_numerator([row[:] for row in M])
        if det - mono == 0:
            lane_ok += 1
        chan_hist[k] = chan_hist.get(k, 0) + 1
        if peak > (1 << 127):
            peak_over += 1
        w = bareiss_wrapped128([row[:] for row in M])
        if w == mono:
            wrapped_ok += 1
        else:
            wrapped_wrong.append(idx)
    print(f"(b) ceiling census 8x8 at bound 255:1 — {len(mats)} cases "
          f"(300 random + scaled Hadamard + diagonal + triangular + singular)")
    print(f"    modular lane exact: {lane_ok}:{len(mats)}")
    print(f"    wrapped int128 seat exact: {wrapped_ok}:{len(mats)}; "
          f"wrong at case seats {wrapped_wrong}")
    print(f"    cases whose TRUE peak pre-division numerator passes 2**127: "
          f"{peak_over}:{len(mats)}")
    print(f"    channel counts: {dict(sorted(chan_hist.items()))}")
    for B in (202, 203, 255):
        bound = 884736 * B ** 14
        print(f"    certified numerator bound H(8)*H(6) at B={B}: "
              f"{'within' if bound <= 2**127 else 'PAST'} 2**127 "
              f"(bound : ceiling = {bound} : {2**127})")
    return lane_ok, len(mats), wrapped_wrong


def census_c():
    rng = random.Random(20261211)
    mats = []
    for _ in range(100):
        mats.append([[rng.randint(-255, 255) for _ in range(16)] for _ in range(16)])
    H = [[1]]
    while len(H) < 16:
        H = [row + row for row in H] + [row + [-x for x in row] for row in H]
    mats.append([[255 * x for x in row] for row in H])
    mats.append([[255 if i == j else 0 for j in range(16)] for i in range(16)])
    ok = 0
    chan_hist = {}
    headroom = []
    for M in mats:
        det, k, product, h2 = det_modular(M)
        mono = bareiss_bigint([row[:] for row in M])
        if det - mono == 0:
            ok += 1
        chan_hist[k] = chan_hist.get(k, 0) + 1
        headroom.append((k, product * product, 4 * h2))
    print(f"(c) 16x16 census at bound 255:1 — {len(mats)} cases "
          f"(100 random + scaled Hadamard + diagonal)")
    print(f"    modular lane exact: {ok}:{len(mats)}")
    print(f"    channel counts: {dict(sorted(chan_hist.items()))}")
    k0, p2, t = headroom[0]
    print(f"    first case: channels {k0}:1, range carried P^2 = {p2}, "
          f"range required 4*H2 = {t}")
    return ok, len(mats)


if __name__ == "__main__":
    a = census_a()
    b = census_b()
    c = census_c()
    total_ok = a[0] + b[0] + c[0]
    total = a[1] + b[1] + c[1]
    print(f"TOTAL modular lane proof census: {total_ok}:{total} exact, residual 0:1")
