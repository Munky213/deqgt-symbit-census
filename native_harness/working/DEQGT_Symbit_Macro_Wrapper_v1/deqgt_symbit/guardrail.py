"""Reversible signed-width guard rail for exact integer computations."""
from __future__ import annotations
from dataclasses import dataclass

from .errors import Refusal


@dataclass(frozen=True)
class GuardedInteger:
    word: int
    overflow_count: int
    guard: int


@dataclass(frozen=True)
class OverflowGuard:
    """Split an exact integer into a signed word and reversible overflow.

    The guard bit is set only outside the inclusive signed range
    [-2**(width-1), 2**(width-1)-1]. The overflow count retains every
    excess bit of information, so decoding is exact and reversible.
    """
    width: int

    def __post_init__(self) -> None:
        if type(self.width) is not int or self.width < 1:
            raise Refusal('ERR_WIDTH', 'guard width must be a positive integer')

    @property
    def modulus(self) -> int:
        return 1 << self.width

    @property
    def lower_bound(self) -> int:
        return -(1 << (self.width - 1))

    @property
    def upper_bound(self) -> int:
        return (1 << (self.width - 1)) - 1

    def encode(self, value: int) -> GuardedInteger:
        if type(value) is not int:
            raise Refusal('ERR_TYPE', 'guarded value must be an integer')
        # Center each modulus-sized block on the signed representable range.
        quotient = (value - self.lower_bound) // self.modulus
        word = value - quotient * self.modulus
        return GuardedInteger(word, quotient, int(quotient != 0))

    def decode(self, encoded: GuardedInteger) -> int:
        if not isinstance(encoded, GuardedInteger):
            raise Refusal('ERR_TYPE', 'guarded integer record required')
        if type(encoded.word) is not int or type(encoded.overflow_count) is not int:
            raise Refusal('ERR_TYPE', 'guard word and overflow count must be integers')
        if type(encoded.guard) is not int or encoded.guard not in (0, 1):
            raise Refusal('ERR_OVERFLOW_GUARD', 'guard must be the bit 0 or 1')
        if not self.lower_bound <= encoded.word <= self.upper_bound:
            raise Refusal('ERR_OVERFLOW_GUARD', 'signed word is outside its width')
        expected_guard = int(encoded.overflow_count != 0)
        if encoded.guard != expected_guard:
            raise Refusal('ERR_OVERFLOW_GUARD', 'guard bit disagrees with overflow count')
        value = encoded.word + encoded.overflow_count * self.modulus
        if self.encode(value) != encoded:
            raise Refusal('ERR_OVERFLOW_GUARD', 'guard record is not canonical')
        return value
