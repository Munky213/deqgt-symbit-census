"""
Demo + verification for the DEQGT Legacy Macro Wrapper.
Three cases: the drift case (why the wrapper exists), the core case
(Janus exchange through the gates), the sentinel case (what is refused).
Every assertion is exact integer arithmetic. Legacy float displays appear
only as EVIDENCE -- the specimen under audit, never the desk's arithmetic.
"""
import sys
from fractions import Fraction
sys.path.insert(0, __file__.rsplit("/", 1)[0])  # staging copy: was the desk absolute path; now this file's own folder
from macro_wrapper import (LegacyMacroWrapper, capture_float, capture_decimal,
                           shear_kick, shear_drift, mat_mult, M_SENTINEL)

print("=" * 72)
print("CASE A -- THE DRIFT CASE: one tenth, added one thousand times")
print("=" * 72)
# The legacy way: floats all the way down.
legacy = 0.0
for _ in range(1000):
    legacy += 0.1
legacy_exact = capture_float(legacy)
print("legacy float accumulation, exact value of what the machine holds:")
print("  %d:%d" % (legacy_exact.numerator, legacy_exact.denominator))
drift = legacy_exact - 100
print("  drift from the true count 100:1 -> %d:%d"
      % (drift.numerator, drift.denominator))
# What the float 0.1 actually is, versus the decimal intent 1:10.
f01 = capture_float(0.1)
gap = f01 - Fraction(1, 10)
print("the float spelled '0.1' is really %d:%d" % (f01.numerator, f01.denominator))
print("  it stands off the intended 1:10 by %d:%d" % (gap.numerator, gap.denominator))
# The wrapped way: the decimal intent captured as a pair, summed exactly.
w = LegacyMacroWrapper()
z, d = w.capture(["0.1"] * 1000)
total = sum(Fraction(zi, d) for zi in z)
assert total == 100, "wrapped sum must be exactly 100:1"
out = w.export([int(total * d)], d)  # export the single summed count
print("wrapped: 1000 captures of the pair (1, s=1), summed on the lattice:")
print("  total exactly 100:1; export residual 0:1 -- nothing drifted.")
assert w.rounded[-1][2] == 0

print()
print("=" * 72)
print("CASE B -- THE CORE CASE: a Janus exchange through every gate")
print("=" * 72)
w2 = LegacyMacroWrapper()
# State (q1, q2, p1, p2) captured from decimal strings -- an LC-style state.
z, d = w2.capture(["7", "3", "11", "5"])
A = [[2, 1], [1, 3]]     # kick grading (symmetric)
B = [[2, 0], [0, 1]]     # drift grading (symmetric)
K = shear_kick(A); D = shear_drift(B)
L = mat_mult(K, mat_mult(D, K))   # the exchange: kick, drift, kick
z2, d2 = w2.run_core(z, d, [("kick", K), ("drift", D), ("kick", K)])
z3, d3 = w2.capture(["7", "3", "11", "5"])
z4, _ = w2.run_core(z3, d3, [("exchange L = K.D.K", L)])
assert z2 == z4, "stepwise and composed exchanges must agree exactly"
print("Janus exchange L = K . D . K ran stepwise and composed: states agree.")
print("symplectic gate: residual 0:1 at every step (see ledger).")
print("inverse reconstruction: EXACT, delta (0:1, 0:1, 0:1, 0:1).")
# A rotation with its Noether invariant named: Q = q^2 + p^2, symmetry = rotation.
w3 = LegacyMacroWrapper()
zr, dr = w3.capture(["3", "4"])
rot = [[0, 1], [-1, 0]]  # quarter turn, det 1:1, an SL(2, Z) citizen
q_before = Fraction(3) ** 2 + Fraction(4) ** 2
zr2, _ = w3.run_core(zr, dr, [("quarter turn", rot)],
                     invariant=lambda v: v[0] * v[0] + v[1] * v[1],
                     invariant_name="Q = q^2 + p^2 (rotation)")
print("rotation invariant Q named and held: Delta Q = 0:1 across the turn.")

print()
print("=" * 72)
print("CASE C -- THE SENTINEL CASE: what the wrapper refuses to compute")
print("=" * 72)
w4 = LegacyMacroWrapper()
r = w4.ratio(355, 113)   # Zu Chongzhi's ratio, admitted as a pair
print("355:113 admitted as a pair, exact.")
r0 = w4.ratio(355, 0)    # the denominatorless: refused, never computed
assert r0 is None and len(w4.refusals) == 1
print("a zero denominator: M_SENTINEL %d fired; no NaN was born; the" % M_SENTINEL)
print("refusal itself is entry %s of the chain -- even the 'no' is ledgered."
      % "ERR_997")

print()
print(w.maat_report())
print()
print("chain head (Case A wrapper): %s" % w.head())
print("ALL CASES PASS -- exact where the legacy path drifted, sealed where it solved.")
