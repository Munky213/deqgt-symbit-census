"""Exact counted relationships. No floating-point arithmetic in this module.

An ExactRatio retains the declared denominator and numerator *as entered*.
Equality is by exact integer cross products; reduction is explicit, not silent.

CLAIM SCOPING (correction of 2026-12-21, preflight check 2) — two seats,
never merged:

* VALUE equality is what ExactRatio.__eq__ decides, by cross products.
  Repeated addition and subtraction on the free pair preserves the value
  exactly and does NOT preserve the pair: starting at 1:1 and adding then
  subtracting 1:d a thousand times returns the pair d^2000:d^2000 — value
  equal to 1:1, pair identity 0:1. No claim in this package may spend a
  value-equality result as a state-recovery (pair-identity) result.
* PAIR identity (state recovery of the representation itself) is
  supported only where the representation is fixed before the arithmetic:
  the fixed-scale seats (ScaledState / encode_scaled, where the cell at a
  declared scale steps by whole cells and returns to the identical pair),
  the modular seats (ModularRatioState, which retains word, count, scale
  and residual), and the capture records (bridge.Capture, which retains
  the source spelling). A claim must name which seat it rides.
"""
from __future__ import annotations
from dataclasses import dataclass
from math import gcd
import re

from .errors import Refusal

_DECIMAL = re.compile(r'^([+-]?)(?:(\d+)(?:\.(\d*))?|\.(\d+))(?:[eE]([+-]?\d+))?$')
_MAX_EXP = 10000  # refuse unbounded hostile text sizes, not a physical law


def _integer(x: int) -> int:
    if type(x) is not int:  # bool is not an integer payload
        raise Refusal('ERR_TYPE', 'integer payload required')
    return x


@dataclass(frozen=True, eq=False)
class ExactRatio:
    numerator: int
    denominator: int = 1

    def __post_init__(self) -> None:
        _integer(self.numerator)
        _integer(self.denominator)
        if self.denominator == 0:
            raise Refusal('ERR_DEN_ZERO', 'denominator must be nonzero')
        if self.denominator < 0:
            object.__setattr__(self, 'numerator', -self.numerator)
            object.__setattr__(self, 'denominator', -self.denominator)

    def __str__(self) -> str:
        return f'{self.numerator}:{self.denominator}'

    def as_dict(self) -> dict[str, str]:
        return {'n': str(self.numerator), 'd': str(self.denominator)}

    @classmethod
    def parse(cls, value: str) -> 'ExactRatio':
        """Colon pair or exact decimal *text*. Never accepts a float."""
        if not isinstance(value, str):
            raise Refusal('ERR_TYPE', 'capture text must be a string')
        s = value.strip()
        if ':' in s:
            parts = s.split(':')
            if len(parts) != 2 or any(not re.fullmatch(r'[+-]?\d+', p.strip()) for p in parts):
                raise Refusal('ERR_PARSE', 'malformed colon-ratio text')
            return cls(int(parts[0]), int(parts[1]))
        m = _DECIMAL.fullmatch(s)
        if not m:
            raise Refusal('ERR_PARSE', 'malformed decimal text')
        sign, whole, tail, fractional_only, exponent = m.groups()
        fract = tail if tail is not None else (fractional_only or '')
        whole = whole or '0'
        exp = int(exponent or '0')
        if abs(exp) > _MAX_EXP or len(whole) + len(fract) > _MAX_EXP:
            raise Refusal('ERR_SCALE', 'input exceeds configured resource limit')
        num = int(whole + fract)
        if sign == '-':
            num = -num
        power = exp - len(fract)
        if power >= 0:
            return cls(num * 10 ** power, 1)
        return cls(num, 10 ** (-power))

    def reduced(self) -> 'ExactRatio':
        factor = gcd(self.numerator, self.denominator)
        return ExactRatio(self.numerator // factor, self.denominator // factor)

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, ExactRatio):
            return NotImplemented
        return self.numerator * other.denominator == other.numerator * self.denominator

    def __lt__(self, other: 'ExactRatio') -> bool:
        return self.numerator * other.denominator < other.numerator * self.denominator

    def cross_difference(self, other: 'ExactRatio') -> int:
        return self.numerator * other.denominator - other.numerator * self.denominator

    def __add__(self, other: 'ExactRatio') -> 'ExactRatio':
        return ExactRatio(self.numerator * other.denominator + other.numerator * self.denominator,
                          self.denominator * other.denominator)

    def __neg__(self) -> 'ExactRatio':
        return ExactRatio(-self.numerator, self.denominator)

    def __sub__(self, other: 'ExactRatio') -> 'ExactRatio':
        return self + (-other)

    def __mul__(self, other: 'ExactRatio') -> 'ExactRatio':
        return ExactRatio(self.numerator * other.numerator, self.denominator * other.denominator)

    def reciprocal(self) -> 'ExactRatio':
        if self.numerator == 0:
            raise Refusal('ERR_DEN_ZERO', 'cannot reciprocate a zero numerator')
        return ExactRatio(self.denominator, self.numerator)

    def __truediv__(self, other: 'ExactRatio') -> 'ExactRatio':
        """Exact cross-product rational composition; never floating division."""
        return self * other.reciprocal()


def mediant(left: ExactRatio, right: ExactRatio) -> dict:
    """Preserves both declared parent pairs; not a quotient addition operation."""
    if not left < right:
        raise Refusal('ERR_ORDER', 'parents must be distinct, increasing ratios')
    child = ExactRatio(left.numerator + right.numerator, left.denominator + right.denominator)
    return {
        'left': left.as_dict(), 'right': right.as_dict(), 'child': child.as_dict(),
        'left_cross': str(left.cross_difference(child)),
        'right_cross': str(child.cross_difference(right)),
        'parent_cross': str(left.cross_difference(right)),
        'strictly_between': left < child < right,
        'farey_neighbors': abs(left.cross_difference(right)) == 1,
    }


@dataclass(frozen=True)
class Power10:
    """Carry magnitude as coefficient × 10^exponent, never as a float."""
    coefficient: int
    exponent: int

    def __post_init__(self) -> None:
        _integer(self.coefficient)
        _integer(self.exponent)
        if self.exponent < 0 or self.exponent > _MAX_EXP:
            raise Refusal('ERR_SCALE', 'nonnegative bounded exponent required')

    @classmethod
    def from_integer(cls, n: int) -> 'Power10':
        _integer(n)
        if n == 0:
            return cls(0, 0)
        exponent = 0
        while n % 10 == 0:
            n //= 10
            exponent += 1
        return cls(n, exponent)

    def restore(self) -> int:
        return self.coefficient * 10 ** self.exponent

    def as_dict(self) -> dict[str, str]:
        return {'coefficient': str(self.coefficient), 'power10': str(self.exponent)}


@dataclass(frozen=True)
class ScaledState:
    """The stored residual makes even a lattice quantization invertible as a RECORD."""
    cell: int
    scale: int
    residual: ExactRatio
    original: ExactRatio

    def recovered(self) -> ExactRatio:
        return ExactRatio(self.cell, self.scale) + self.residual

    def as_dict(self) -> dict:
        return {'cell': str(self.cell), 'scale': str(self.scale),
                'residual': self.residual.as_dict(), 'original': self.original.as_dict(),
                'recovered': self.recovered().as_dict()}


@dataclass(frozen=True)
class ModularRatioState:
    """Reversible modular encoding of a scaled exact N:D value."""
    word: int
    width: int
    modular_count: int
    scale: int
    residual: ExactRatio
    original: ExactRatio

    @property
    def modulus(self) -> int:
        return 1 << self.width

    def recovered(self) -> ExactRatio:
        scaled_integer = self.word + self.modular_count * self.modulus
        return ExactRatio(scaled_integer, self.scale) + self.residual

    def as_dict(self) -> dict:
        return {
            'word': str(self.word),
            'width': str(self.width),
            'modulus': str(self.modulus),
            'modular_count': str(self.modular_count),
            'scale': str(self.scale),
            'residual': self.residual.as_dict(),
            'original': self.original.as_dict(),
            'recovered': self.recovered().as_dict(),
        }


def encode_modular_ratio(exact: ExactRatio, width: int,
                         scale: int) -> ModularRatioState:
    """Encode an N:D ratio as modular word + count + exact fractional remainder.

    Neither modular wrap nor fractional truncation is discarded. The
    original value is recovered exactly from all three seats.
    """
    _integer(width)
    _integer(scale)
    if width < 1:
        raise Refusal('ERR_SIZE', 'modular word width must be positive')
    if scale < 1:
        raise Refusal('ERR_SCALE', 'modular weight scale must be positive')
    if not isinstance(exact, ExactRatio):
        raise Refusal('ERR_TYPE', 'modular encoding requires an ExactRatio')
    scaled_numerator = exact.numerator * scale
    integer_part, remainder = divmod(scaled_numerator, exact.denominator)
    modulus = 1 << width
    modular_count, word = divmod(integer_part, modulus)
    residual = ExactRatio(remainder, exact.denominator * scale)
    encoded = ModularRatioState(word, width, modular_count, scale,
                                residual, exact)
    if encoded.recovered() != exact:
        raise Refusal('ERR_INVERSE', 'modular ratio round trip failed')
    return encoded


def encode_scaled(exact: ExactRatio, scale: int, *, allow_residual: bool = False) -> ScaledState:
    _integer(scale)
    if scale < 1:
        raise Refusal('ERR_SCALE', 'scale must be positive')
    n = exact.numerator * scale
    d = exact.denominator
    cell, remainder = divmod(n, d)  # integer operation; remainder is never discarded
    residual = ExactRatio(remainder, d * scale)
    if remainder and not allow_residual:
        raise Refusal('ERR_LATTICE_RESIDUAL', f'lattice cannot represent exact value; remainder={remainder}:{d * scale}')
    out = ScaledState(cell, scale, residual, exact)
    if out.recovered() != exact:
        raise Refusal('ERR_INVERSE', 'scaled round trip failed')
    return out


@dataclass(frozen=True)
class Measurement:
    value: ExactRatio
    unit: str

    def __add__(self, other: 'Measurement') -> 'Measurement':
        if not self.unit or self.unit != other.unit:
            raise Refusal('ERR_UNIT_MIX', 'different or unspecified unit dimensions')
        return Measurement(self.value + other.value, self.unit)
