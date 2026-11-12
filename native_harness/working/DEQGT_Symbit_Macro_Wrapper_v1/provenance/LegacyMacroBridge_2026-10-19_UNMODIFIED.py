"""LegacyMacroBridge — corrected implementation (2026-10-19).

Supersedes the uploaded sketch `LegacyMacroBridgeWrap.py`, whose two seats
were refuted at intake: it encoded by round(s * x) (silent rounding at the
capture gate) and swapped the integer 0 for a -1 sentinel in the data path
(a collision with every legitimate -1 state, and a contradiction of the
ledger whose commonest verdict is a residual of exactly 0:1).

This bridge follows the sealed law instead:

  capture   -- exact, by the door the value arrived through:
               decimal text -> the ratio the text declares;
               a binary64 value -> the exact binary rational it contains.
  state     -- integers and ratios only; 0 is a counted state and is
               carried as 0; -1 is a counted state and is carried as -1.
  transform -- only through admitted exact maps (the caller's gate).
  export    -- to a legacy float ONLY with the export residual booked
               beside it: r_export = represented - exact. No bare floats.

There is no rounding seat anywhere in this file and no sentinel.
"""
from __future__ import annotations

import math
from fractions import Fraction


class BridgeRefusal(Exception):
    """A named refusal. The bridge never substitutes a plausible value."""


def capture_decimal_text(text: str) -> Fraction:
    """'0.1' -> 1:10, exactly the ratio the text declares."""
    t = text.strip()
    body = t.lstrip("+-")
    if not body or not all(ch.isdigit() or ch == "." for ch in body) \
            or body.count(".") > 1:
        raise BridgeRefusal(f"malformed decimal text: {text!r}")
    return Fraction(t)


def capture_binary64(value: float) -> Fraction:
    """The exact binary rational a float actually contains.
    0.1 -> 3602879701896397:36028797018963968, never 1:10 by courtesy."""
    if not isinstance(value, float):
        raise BridgeRefusal("capture_binary64 expects a float")
    if math.isnan(value) or math.isinf(value):
        raise BridgeRefusal("non-finite payload quarantined")
    num, den = value.as_integer_ratio()
    return Fraction(num, den)


def capture_int(value: int) -> Fraction:
    if not isinstance(value, int) or isinstance(value, bool):
        raise BridgeRefusal("capture_int expects an int")
    return Fraction(value, 1)


def encode_scaled(fr: Fraction, scale: int) -> tuple[int, Fraction]:
    """Encode a ratio onto an integer lattice at a declared scale, exactly.

    Returns (integer_state, capture_residue). The encoding is exact iff
    fr * scale is an integer; otherwise the residue -- the exact part of
    the value the lattice at this scale cannot hold -- is RETURNED, named,
    never rounded away. The caller books it or chooses a finer scale.
    """
    if scale <= 0:
        raise BridgeRefusal("scale must be a positive integer count")
    scaled = fr * scale
    if scaled.denominator == 1:
        return scaled.numerator, Fraction(0)
    whole = scaled.numerator // scaled.denominator  # floor, for the record
    residue = fr - Fraction(whole, scale)
    return whole, residue


def decode_scaled(integer_state: int, scale: int) -> Fraction:
    """The exact ratio an integer state at this scale represents."""
    if scale <= 0:
        raise BridgeRefusal("scale must be a positive integer count")
    if not isinstance(integer_state, int) or isinstance(integer_state, bool):
        raise BridgeRefusal("integer state required")
    return Fraction(integer_state, scale)


def export_binary64(exact: Fraction) -> dict:
    """Egress to a legacy float, with the residual booked on the face."""
    y = float(exact)
    represented = capture_binary64(y)
    return {
        "legacy_float": y,
        "represented": represented,
        "exact": exact,
        "r_export": represented - exact,
    }
