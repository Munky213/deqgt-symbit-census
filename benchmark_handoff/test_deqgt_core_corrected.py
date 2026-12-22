"""Regression tests for the Gate 1 capture correction (2026-12-21).

Preflight check 1: encode_decimal canonicalizes by stripping trailing
zeros, so the source spelling was lost before the record was made —
across the nine Suite A fixtures the value residuals vanished 9:9 but
the literal text returned only 8:9 ("0.500" -> (5, 1) -> "0.5").

The corrected core's capture seat must return the literal spelling
9:9 while leaving every canonical pair — and therefore every existing
Suite A fixture and expected output — exactly as it stood.

Run: python3 test_deqgt_core_corrected.py   (exits nonzero on failure)
"""
import sys
from fractions import Fraction

from deqgt_core_corrected import (capture_decimal, decode_capture,
                                  decode_decimal, encode_decimal,
                                  pair_to_fraction)

CASES = [("0.9", (9, 1)), ("0.09", (9, 2)), ("0.5", (5, 1)),
         ("2.5", (25, 1)), ("355.113", (355113, 3)),
         ("1420.405751768", (1420405751768, 9)),
         ("42", (42, 0)), ("-0.25", (-25, 2)), ("0.500", (5, 1))]

failures = []


def check(name, ok, detail=""):
    print("%s %s %s" % ("PASS" if ok else "FAIL", name, detail))
    if not ok:
        failures.append(name)


# 1. Canonical pairs unchanged — the correction disturbs no fixture.
for text, want in CASES:
    got = encode_decimal(text)
    check("canonical pair %s" % text, got == want,
          "pair=%d,%d" % got)

# 2. Literal spelling returns through the capture seat: 9:9.
literal = 0
for text, _ in CASES:
    rec = capture_decimal(text)
    back = decode_capture(rec)
    literal += back == text
    check("literal return %s" % text, back == text,
          "raw_pair=%d,%d returned=%s" % (rec["raw_pair"][0],
                                          rec["raw_pair"][1], back))
check("literal census", literal == 9, "%d:9 literal returns" % literal)

# 3. The named seat itself: "0.500" keeps its scale at the raw seat.
rec = capture_decimal("0.500")
check("0.500 raw seat", rec["raw_pair"] == (500, 3)
      and rec["canonical_pair"] == (5, 1),
      "raw=500,3 canonical=5,1; cross difference 500*10 - 5*1000 = 0")

# 4. Value never moves between the raw and canonical seats.
for text, _ in CASES:
    rec = capture_decimal(text)
    check("value preserved %s" % text,
          pair_to_fraction(rec["raw_pair"])
          == pair_to_fraction(rec["canonical_pair"]))

# 5. Spellings of one value stay distinct at the raw seat.
a, b = capture_decimal("0.125"), capture_decimal("0.1250")
check("125:1000 vs 1250:10000 distinct",
      a["raw_pair"] == (125, 3) and b["raw_pair"] == (1250, 4)
      and a["raw_pair"] != b["raw_pair"]
      and pair_to_fraction(a["raw_pair"]) == pair_to_fraction(b["raw_pair"])
      == Fraction(1, 8),
      "raw pairs (125,3) and (1250,4); one value 1:8")

# 6. decode_decimal on a raw pair is the literal spelling.
check("decode raw pair", decode_decimal((500, 3)) == "0.500")

print("FAILURES: %d" % len(failures))
sys.exit(1 if failures else 0)
