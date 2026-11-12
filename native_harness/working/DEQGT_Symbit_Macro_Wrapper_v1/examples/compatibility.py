"""Run from package root: python -m examples.compatibility"""
from pathlib import Path
from tempfile import TemporaryDirectory
from deqgt_symbit import AuditLedger, compatibility_observer, MacroWrapper, ExactRatio, export_binary64


def legacy_code(value):
    # The original legacy function is NOT modified; this uses its own float math.
    return value + float('0.2')


with TemporaryDirectory() as directory:
    audit = AuditLedger(Path(directory) / 'audit.jsonl')
    observed = compatibility_observer(legacy_code, audit)
    original = legacy_code(float('0.1'))
    wrapped = observed(float('0.1'))
    assert original == wrapped
    assert observed.audit_status() == ()

    macro = MacroWrapper(audit)
    sample = macro.capture('0.1')
    admitted = macro.admit(((1, 1), (0, 1)), (0, 0), require_symplectic=True)
    result = macro.transition((113, 226), admitted)
    assert result['recovered'] == ['113', '226']

    # This conversion is EXPLICIT and its residual is retained.
    legacy_boundary = export_binary64(ExactRatio(1, 10), ledger=audit, accept_residual=True)
    assert legacy_boundary.residual != ExactRatio(0, 1)
    print('same legacy output:', original == wrapped)
    print('captured exact pair:', sample.exact)
    print('symbit inverse:', ','.join(result['recovered']))
    print('export residual:', legacy_boundary.residual.reduced())
    print('ledger:', audit.verify())
