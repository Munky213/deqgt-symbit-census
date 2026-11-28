"""Non-disruptive, opt-in exact boundary adapters for legacy applications."""
from __future__ import annotations
from dataclasses import dataclass
from fractions import Fraction
import math
import struct
from typing import Any, Callable

from .errors import Refusal
from .epsilon import MachineEpsilonLedger
from .exact import ExactRatio
from .ledger import AuditLedger
from .symbit import Symbit, State, symplectic


@dataclass(frozen=True)
class Capture:
    exact: ExactRatio
    kind: str
    source: str

    def as_dict(self) -> dict:
        return {'kind': self.kind, 'source': self.source, 'exact': self.exact.as_dict()}


def capture_text(raw: str) -> Capture:
    return Capture(ExactRatio.parse(raw), 'decimal_or_colon_text', raw)


def capture_binary64(value: float) -> Capture:
    """Capture the exact rational value PLUS the complete original IEEE-754 bits.

    Signed zero bit patterns remain distinct in source even though both are 0:1.
    Infinity and NaN never cross the numeric core.
    """
    if type(value) is not float:
        raise Refusal('ERR_TYPE', 'binary64 capture requires an actual Python float')
    bits = struct.pack('!d', value).hex()
    if not math.isfinite(value):
        raise Refusal('ERR_NONFINITE', f'binary64 bits={bits} represent non-finite value')
    n, d = value.as_integer_ratio()
    return Capture(ExactRatio(n, d), 'binary64', bits)


def capture_integer(value: int) -> Capture:
    if type(value) is not int:
        raise Refusal('ERR_TYPE', 'integer capture requires int')
    return Capture(ExactRatio(value, 1), 'integer', str(value))


def capture_any(value: Any) -> Capture:
    if type(value) is int:
        return capture_integer(value)
    if type(value) is float:
        return capture_binary64(value)
    if type(value) is str:
        return capture_text(value)
    raise Refusal('ERR_TYPE', f'unsupported capture type {type(value).__name__}')


@dataclass(frozen=True)
class Export:
    legacy_value: float
    exact: ExactRatio
    represented: ExactRatio
    residual: ExactRatio
    legacy_bits: str
    policy: str

    def as_dict(self) -> dict:
        return {'legacy_bits': self.legacy_bits, 'exact': self.exact.as_dict(),
                'represented': self.represented.as_dict(), 'residual': self.residual.as_dict(),
                'policy': self.policy}


def assess_binary64(exact: ExactRatio) -> Export:
    """Only this *boundary* invokes finite-precision binary64 conversion."""
    try:
        value = float(Fraction(exact.numerator, exact.denominator))
    except (OverflowError, ValueError) as e:
        raise Refusal('ERR_EXPORT_RANGE', 'exact value outside binary64 range') from e
    if not math.isfinite(value):
        raise Refusal('ERR_EXPORT_RANGE', 'export generated non-finite binary64')
    captured = capture_binary64(value)
    residual = captured.exact - exact
    return Export(value, exact, captured.exact, residual, captured.source,
                  'representable' if residual == ExactRatio(0, 1) else 'residual_pending')


def export_binary64(exact: ExactRatio, *, ledger: AuditLedger | None = None,
                    epsilon_ledger: MachineEpsilonLedger | None = None,
                    accept_residual: bool = False) -> Export:
    """Strict by default. Residual is BOOKED before a refusal, when ledger is supplied.

    Opt-in override returns both float and exact residual, never a bare float.
    """
    if (ledger is not None and epsilon_ledger is not None
            and ledger.filepath.resolve() == epsilon_ledger.filepath.resolve()):
        raise Refusal('ERR_EPSILON', 'epsilon and general audit ledgers need separate files')
    result = assess_binary64(exact)
    exact_match = result.residual == ExactRatio(0, 1)
    if epsilon_ledger is not None:
        epsilon_ledger.record(result)
    if ledger is not None:
        ledger.append({'kind': 'export_boundary', **result.as_dict(),
                       'decision': 'admitted' if exact_match or accept_residual else 'refused'})
    if not exact_match and not accept_residual:
        raise Refusal('ERR_EXPORT_TOL', f'binary64 residual={result.residual}; strict export refused')
    return Export(result.legacy_value, result.exact, result.represented, result.residual,
                  result.legacy_bits, 'exact' if exact_match else 'explicit_residual_override')


class MacroWrapper:
    """New wrapper state only; never rewrites the host function or its storage."""
    def __init__(self, ledger: AuditLedger):
        self.ledger = ledger
        self.checkpoint: tuple[int, ...] | None = None

    def capture(self, value: int | float | str) -> Capture:
        try:
            result = capture_any(value)
            self.ledger.append({'kind': 'capture', **result.as_dict()})
            return result
        except Refusal as e:
            self.ledger.append({'kind': 'refusal', 'code': e.code, 'detail': e.detail,
                                'seat': 'capture'})
            raise

    def admit(self, A, b, *, require_symplectic: bool = False,
              named_mirror: bool = False) -> Symbit:
        """Build an admitted transition and ledger either the proof or refusal."""
        try:
            sym = Symbit(A, b, require_symplectic, named_mirror)
            self.ledger.append({
                'kind': 'symbit_admission', 'determinant': f'{sym.determinant}:1',
                'matrix': [[str(x) for x in row] for row in sym.A],
                'bias': [str(x) for x in sym.b],
                'symplectic_required': require_symplectic,
                'symplectic_verified': symplectic(sym.A) if require_symplectic else None,
                'mirror_named': named_mirror, 'status': 'PASS',
            })
            return sym
        except Refusal as e:
            self.ledger.append({'kind': 'refusal', 'seat': 'symbit_admission',
                                'code': e.code, 'detail': e.detail,
                                'checkpoint_unchanged': True})
            raise

    def transition(self, state: State, symbit: Symbit) -> dict:
        """Checkpoint changes only AFTER the inverse check AND ledger commit."""
        try:
            verified = symbit.verify(state)
            self.ledger.append({'kind': 'symbit_verified', **verified})
            self.checkpoint = tuple(int(n) for n in verified['transformed'])
            return verified
        except Refusal as e:
            self.ledger.append({'kind': 'refusal', 'code': e.code, 'detail': e.detail,
                                'seat': 'symbit', 'checkpoint_unchanged': True})
            raise

    def legacy_call(self, fn: Callable, *args: Any, **kwargs: Any) -> tuple[Any, dict]:
        """Calls the original function ONCE; returns its ORIGINAL object unchanged.

        The observation is not a claim of reversibility or physical conservation.
        This is strict audit mode: if logging fails, it raises AFTER the call. Do not
        use around non-repeatable side effects unless that policy is acceptable.
        """
        try:
            result = fn(*args, **kwargs)
        except BaseException as e:
            try:
                self.ledger.append({'kind': 'legacy_exception', 'exception_type': type(e).__name__})
            except Exception:
                pass
            raise
        try:
            observed = capture_any(result).as_dict()
        except Refusal as e:
            observed = {'kind': 'unsupported_return_type', 'type': type(result).__name__,
                        'capture_code': e.code}
        digest = self.ledger.append({'kind': 'legacy_observation', 'result': observed,
                                     'host_unchanged': True, 'host_result_conserved': True,
                                     'reversibility_claim': False})
        return result, {'record_hash': digest, 'captured': observed}


def compatibility_observer(fn: Callable, ledger: AuditLedger) -> Callable:
    """Best-effort audit with original return/exception preserved, even on log failures.

    This adapter is for availability, not a strict verified path: failures of the
    sidecar are never represented as successful verification. Call audit_status()
    to inspect them, rather than mistaking unchanged behavior for certified math.
    """
    status: list[str] = []

    def observed(*args, **kwargs):
        try:
            result = fn(*args, **kwargs)
        except BaseException as e:
            try:
                ledger.append({'kind': 'legacy_exception', 'exception_type': type(e).__name__})
            except Exception as log_error:
                status.append(f'UNVERIFIED_LOG_FAILURE:{type(log_error).__name__}')
            raise
        try:
            try:
                captured = capture_any(result).as_dict()
            except Refusal as error:
                captured = {'kind': 'unsupported', 'capture_refusal': error.code}
            ledger.append({'kind': 'legacy_observation', 'captured': captured,
                           'reversibility_claim': False})
        except Exception as log_error:
            status.append(f'UNVERIFIED_LOG_FAILURE:{type(log_error).__name__}')
        return result

    observed.audit_status = lambda: tuple(status)
    return observed
