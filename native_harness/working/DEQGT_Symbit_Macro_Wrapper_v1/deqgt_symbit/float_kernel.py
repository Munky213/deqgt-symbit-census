"""Non-invasive float capture with reversible compact modular N:D encoding."""
from __future__ import annotations
from dataclasses import dataclass
import json
import struct
from typing import Protocol

from .bridge import capture_binary64
from .errors import Refusal
from .epsilon import EpsilonAssessment, MachineEpsilonLedger
from .exact import ExactRatio, ModularRatioState, encode_modular_ratio
from .symbit import Symbit


_TRANSFER_SCHEMA = 'deqgt-symbit.float-modular.v1'


def _wire_value(value):
    if value is None or type(value) is bool or isinstance(value, str):
        return value
    if type(value) is int:
        return str(value)
    if type(value) is float:
        raise Refusal('ERR_TRANSFER_NUMBER',
                      'floating-point JSON values are forbidden on transfer')
    if isinstance(value, ExactRatio):
        return value.as_dict()
    if isinstance(value, (tuple, list)):
        return [_wire_value(item) for item in value]
    if isinstance(value, dict):
        if any(not isinstance(key, str) for key in value):
            raise Refusal('ERR_TRANSFER_JSON', 'transfer object keys must be strings')
        return {key: _wire_value(item) for key, item in value.items()}
    raise Refusal('ERR_TRANSFER_JSON',
                  'unsupported transfer value: %s' % type(value).__name__)


def _reject_json_number(token):
    raise Refusal('ERR_TRANSFER_NUMBER',
                  'JSON numeric token %s refused; send decimal strings' % token)


def _unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise Refusal('ERR_TRANSFER_JSON', 'duplicate JSON object key')
        result[key] = value
    return result


def parse_transfer_json(payload: str) -> dict:
    """Parse only canonical transfer JSON with all numeric counts as strings."""
    if not isinstance(payload, str):
        raise Refusal('ERR_TRANSFER_JSON', 'transfer payload must be text')
    try:
        value = json.loads(
            payload, parse_int=_reject_json_number,
            parse_float=_reject_json_number, parse_constant=_reject_json_number,
            object_pairs_hook=_unique_object)
    except Refusal:
        raise
    except json.JSONDecodeError as error:
        raise Refusal('ERR_TRANSFER_JSON', 'malformed transfer JSON') from error
    if not isinstance(value, dict) or value.get('schema') != _TRANSFER_SCHEMA:
        raise Refusal('ERR_TRANSFER_JSON', 'unsupported transfer schema')
    canonical = json.dumps(value, sort_keys=True, ensure_ascii=True,
                           separators=(',', ':'), allow_nan=False)
    if canonical != payload:
        raise Refusal('ERR_TRANSFER_JSON', 'noncanonical transfer JSON')
    return value


class IrreversibleCostKernel(Protocol):
    def ingest(self, signal: int, name: str, *, irreversible_bits: int = 0,
               temperature: object = None) -> dict: ...


@dataclass(frozen=True)
class FloatKernelResult:
    original_value: float
    source_bits: str
    exact: ExactRatio
    modular: ModularRatioState
    truncation_flag: int
    epsilon: EpsilonAssessment | None
    cost_record: dict | None
    phase_input: tuple[int, ...]
    phase_transformed: tuple[int, ...]
    phase_report: dict

    def as_dict(self) -> dict:
        return _wire_value({
            'schema': _TRANSFER_SCHEMA,
            'numeric_encoding': 'decimal strings; no JSON number tokens',
            'original_binary64_bits': self.source_bits,
            'exact': self.exact.as_dict(),
            'modular': self.modular.as_dict(),
            'truncation_flag': self.truncation_flag,
            'epsilon': self.epsilon.as_dict() if self.epsilon is not None else None,
            'cost': self.cost_record,
            'phase_input': self.phase_input,
            'phase_transformed': self.phase_transformed,
            'phase_report': self.phase_report,
        })

    def to_json(self) -> str:
        return json.dumps(self.as_dict(), sort_keys=True, ensure_ascii=True,
                          separators=(',', ':'), allow_nan=False)


class FloatModularKernel:
    """Capture floats reversibly and require an admitted symplectic phase map."""

    def __init__(self, *, epsilon_ledger: MachineEpsilonLedger | None = None,
                 cost_kernel: IrreversibleCostKernel | None = None,
                 symbit: Symbit):
        if not isinstance(symbit, Symbit) or not symbit.require_symplectic:
            raise Refusal('ERR_SYMPLECTIC',
                          'float kernel requires an admitted symplectic Symbit')
        if symbit.determinant != 1:
            raise Refusal('ERR_DET', 'phase-space Jacobian determinant must be +1')
        self.epsilon_ledger = epsilon_ledger
        self.cost_kernel = cost_kernel
        self.symbit = symbit

    def process(self, value: float, width: int, scale: int, *,
                phase_state: tuple[int, ...],
                name: str = 'float modular capture',
                irreversible_bits: int = 0,
                temperature: object = None) -> FloatKernelResult:
        capture = capture_binary64(value)
        modular = encode_modular_ratio(capture.exact, width, scale)
        truncation_flag = int(modular.residual.numerator != 0)
        phase_report = self.symbit.verify(phase_state)
        if (phase_report['determinant'] != '1:1'
                or not phase_report['symplectic_pass']
                or any(residual != '0:1' for residual in phase_report['residual'])):
            raise Refusal('ERR_SYMPLECTIC',
                          'phase map failed determinant, Omega, or inverse verification')

        cost_record = None
        if self.cost_kernel is None:
            if irreversible_bits != 0 or temperature is not None:
                raise Refusal('ERR_COST_KERNEL',
                              'explicit irreversible cost requires a cost ledger')
        else:
            cost_record = self.cost_kernel.ingest(
                truncation_flag, name, irreversible_bits=irreversible_bits,
                temperature=temperature)

        epsilon = (self.epsilon_ledger.record_capture(value)
                   if self.epsilon_ledger is not None else None)
        return FloatKernelResult(
            original_value=value,
            source_bits=capture.source,
            exact=capture.exact,
            modular=modular,
            truncation_flag=truncation_flag,
            epsilon=epsilon,
            cost_record=cost_record,
            phase_input=tuple(phase_state),
            phase_transformed=tuple(int(n) for n in phase_report['transformed']),
            phase_report=phase_report,
        )

    def inverse(self, result: FloatKernelResult) -> tuple[float, tuple[int, ...]]:
        """Recover the original float bits and phase state or refuse."""
        if not isinstance(result, FloatKernelResult):
            raise Refusal('ERR_TYPE', 'float kernel result required')
        if (result.modular.original != result.exact
                or result.modular.recovered() != result.exact):
            raise Refusal('ERR_INVERSE', 'modular ratio residual failed reversal')
        verified = self.symbit.verify(result.phase_input)
        if (tuple(int(n) for n in verified['transformed']) != result.phase_transformed
                or self.symbit.inverse(result.phase_transformed) != result.phase_input):
            raise Refusal('ERR_INVERSE', 'symplectic phase state failed reversal')
        try:
            restored = struct.unpack('!d', bytes.fromhex(result.source_bits))[0]
        except (ValueError, struct.error) as error:
            raise Refusal('ERR_INVERSE', 'malformed original binary64 bits') from error
        restored_capture = capture_binary64(restored)
        if (restored_capture.source != result.source_bits
                or restored_capture.exact != result.exact):
            raise Refusal('ERR_INVERSE', 'binary64 payload failed exact restoration')
        return restored, result.phase_input
