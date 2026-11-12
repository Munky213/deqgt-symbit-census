"""CLI demonstration; no external applications are modified or patched."""
from __future__ import annotations
import argparse
import json
import tempfile
from pathlib import Path
from .bridge import MacroWrapper, capture_binary64, export_binary64
from .errors import Refusal
from .exact import ExactRatio, Power10, mediant, encode_scaled
from .ledger import AuditLedger
from .symbit import Symbit
from .patterns import lead_multiples, fibonacci_and_doubling


def demo(path: str | None):
    context = tempfile.TemporaryDirectory(prefix='deqgt_symbit_') if path is None else None
    try:
        p = Path(path) if path else Path(context.name) / 'audit.jsonl'
        ledger = AuditLedger(p)
        macro = MacroWrapper(ledger)
        one_tenth = macro.capture('0.1')
        binary_legacy = macro.capture(float('0.1'))
        shear = macro.admit(((1, 1), (0, 1)), (0, 0), require_symplectic=True)
        result = macro.transition((113, 226), shear)
        try:
            export_binary64(ExactRatio(355, 113), ledger=ledger)
        except Refusal as e:
            refusal = e.code
        else:
            refusal = 'UNEXPECTED_ADMISSION'
        report = {
            'text_exact': one_tenth.exact.as_dict(),
            'binary64_exact': binary_legacy.exact.as_dict(),
            'binary64_minus_text': (binary_legacy.exact - one_tenth.exact).reduced().as_dict(),
            'symbit': result,
            'strict_export': refusal,
            'parent_sensitive_mediant': mediant(ExactRatio(1, 3), ExactRatio(1, 2)),
            'power_scale': Power10.from_integer(1440000).as_dict(),
            '3_6_9_patterns': {str(k): lead_multiples(k) for k in (3, 6, 9)},
            'fibonacci_doubling': fibonacci_and_doubling(12),
            'ledger_verification': ledger.verify(),
            'ledger_file': str(p) if path else 'temporary (deleted after demo)',
        }
        print(json.dumps(report, sort_keys=True, indent=2))
    finally:
        if context is not None:
            context.cleanup()


def main():
    ap = argparse.ArgumentParser(description='DEQGT Symbit exact boundary and audit prototype')
    command = ap.add_subparsers(dest='command', required=True)
    d = command.add_parser('demo', help='run strict bench with a temporary ledger by default')
    d.add_argument('--ledger', help='explicit destination for a persistent JSONL ledger')
    c = command.add_parser('capture', help='parse exact colon or decimal text without using float')
    c.add_argument('text')
    v = command.add_parser('verify-ledger', help='verify previously created JSONL ledger')
    v.add_argument('path')
    args = ap.parse_args()
    try:
        if args.command == 'demo':
            demo(args.ledger)
        elif args.command == 'capture':
            val = ExactRatio.parse(args.text)
            print(json.dumps({'exact': val.as_dict(), 'reduced': val.reduced().as_dict()}))
        else:
            print(json.dumps(AuditLedger(args.path).verify(), sort_keys=True))
    except Refusal as e:
        print(json.dumps({'status': 'REFUSED', 'code': e.code, 'detail': e.detail}))
        raise SystemExit(2)


if __name__ == '__main__':
    main()
