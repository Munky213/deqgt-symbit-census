"""Separate IEEE-754 rounding ledger; exact Symbit arithmetic stays untouched."""
from __future__ import annotations
from dataclasses import dataclass
import math
import struct
from pathlib import Path
from typing import TYPE_CHECKING

from .errors import Refusal
from .exact import ExactRatio
from .ledger import AuditLedger

if TYPE_CHECKING:
    from .bridge import Export


_BINARY64_EPSILON = ExactRatio(1, 1 << 52)


@dataclass(frozen=True)
class EpsilonAssessment:
    machine_epsilon: ExactRatio
    ulp: ExactRatio
    residual: ExactRatio
    error_in_ulps: ExactRatio
    half_ulp_bound: ExactRatio
    within_half_ulp: bool
    legacy_bits: str

    def as_dict(self) -> dict[str, object]:
        return {
            'format': 'IEEE-754 binary64',
            'machine_epsilon': self.machine_epsilon.as_dict(),
            'ulp': self.ulp.as_dict(),
            'residual': self.residual.as_dict(),
            'error_in_ulps': self.error_in_ulps.as_dict(),
            'half_ulp_bound': self.half_ulp_bound.as_dict(),
            'within_half_ulp': self.within_half_ulp,
            'legacy_bits': self.legacy_bits,
        }


class MachineEpsilonLedger:
    """Append exact binary64 rounding assessments to a dedicated ledger."""

    def __init__(self, filepath: str | Path):
        self._ledger = AuditLedger(filepath)

    @property
    def filepath(self) -> Path:
        return self._ledger.filepath

    def assess(self, export: 'Export') -> EpsilonAssessment:
        if type(export.legacy_value) is not float or not math.isfinite(export.legacy_value):
            raise Refusal('ERR_EPSILON', 'finite binary64 export required')
        if not all(isinstance(value, ExactRatio) for value in
                   (export.exact, export.represented, export.residual)):
            raise Refusal('ERR_EPSILON', 'exact ratio fields required')
        if export.represented - export.residual != export.exact:
            raise Refusal('ERR_EPSILON', 'export residual does not reconcile')
        represented_n, represented_d = export.legacy_value.as_integer_ratio()
        if ExactRatio(represented_n, represented_d) != export.represented:
            raise Refusal('ERR_EPSILON', 'represented value disagrees with binary64 payload')
        if struct.pack('!d', export.legacy_value).hex() != export.legacy_bits:
            raise Refusal('ERR_EPSILON', 'bit payload disagrees with binary64 value')

        ulp_float = math.ulp(export.legacy_value)
        ulp_n, ulp_d = ulp_float.as_integer_ratio()
        ulp = ExactRatio(ulp_n, ulp_d)
        magnitude = ExactRatio(abs(export.residual.numerator),
                               export.residual.denominator)
        error_in_ulps = magnitude / ulp
        half_ulp = ulp / ExactRatio(2)
        return EpsilonAssessment(
            machine_epsilon=_BINARY64_EPSILON,
            ulp=ulp,
            residual=export.residual,
            error_in_ulps=error_in_ulps,
            half_ulp_bound=half_ulp,
            within_half_ulp=magnitude < half_ulp or magnitude == half_ulp,
            legacy_bits=export.legacy_bits,
        )

    def record_capture(self, value: float) -> EpsilonAssessment:
        """Record an exact capture; input capture itself introduces no rounding."""
        if type(value) is not float or not math.isfinite(value):
            raise Refusal('ERR_EPSILON', 'finite binary64 capture required')
        bits = struct.pack('!d', value).hex()
        ulp_n, ulp_d = math.ulp(value).as_integer_ratio()
        ulp = ExactRatio(ulp_n, ulp_d)
        zero = ExactRatio(0)
        assessment = EpsilonAssessment(
            machine_epsilon=_BINARY64_EPSILON,
            ulp=ulp,
            residual=zero,
            error_in_ulps=zero,
            half_ulp_bound=ulp / ExactRatio(2),
            within_half_ulp=True,
            legacy_bits=bits,
        )
        self._ledger.append({'kind': 'binary64_exact_capture',
                             **assessment.as_dict()})
        return assessment

    def record(self, export: 'Export') -> EpsilonAssessment:
        assessment = self.assess(export)
        self._ledger.append({'kind': 'binary64_epsilon_boundary',
                             **assessment.as_dict()})
        return assessment

    def verify(self) -> dict:
        return self._ledger.verify()
