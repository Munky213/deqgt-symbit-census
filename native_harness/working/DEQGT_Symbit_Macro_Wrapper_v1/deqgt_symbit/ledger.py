"""Append-only, SHA-256 hash-linked event ledger, single-writer fail-closed lock.

SHA-256 proves content linkage against a separately trusted head, not authorship.
For multi-host writes use an external transaction coordinator; this file is local-only.
"""
from __future__ import annotations
from contextlib import contextmanager
from hashlib import sha256
from pathlib import Path
from typing import Any
import json
import os

from .errors import Refusal


def _canonical(value: Any) -> bytes:
    return json.dumps(value, sort_keys=True, ensure_ascii=True, separators=(',', ':'),
                      allow_nan=False).encode('ascii')


GENESIS = sha256(b'DEQGT-SYMBIT-MACRO-WRAP-v1').hexdigest()


@contextmanager
def _lock(path: Path):
    lock_path = Path(str(path) + '.lock')
    try:
        fd = os.open(lock_path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
    except FileExistsError as e:
        raise Refusal('ERR_LEDGER_LOCK', f'ledger is locked: {lock_path}') from e
    try:
        with os.fdopen(fd, 'w', encoding='utf-8') as f:
            f.write(str(os.getpid()))
        yield
    finally:
        lock_path.unlink(missing_ok=True)


class AuditLedger:
    def __init__(self, filepath: str | Path):
        self.filepath = Path(filepath)
        if not self.filepath.parent.is_dir():
            raise Refusal('ERR_PROVENANCE', 'ledger parent directory does not exist')

    def verify(self) -> dict:
        head = GENESIS
        count = 0
        if not self.filepath.exists():
            return {'ok': True, 'count': 0, 'head': head}
        with self.filepath.open('rb') as f:
            for raw in f:
                count += 1
                if not raw.endswith(b'\n'):
                    raise Refusal('ERR_PROVENANCE', f'incomplete ledger record {count}')
                try:
                    record = json.loads(raw)
                    if set(record) != {'index', 'previous', 'event', 'sha256'}:
                        raise ValueError('ledger schema violation')
                    if raw != _canonical(record) + b'\n':
                        raise ValueError('ledger bytes differ from canonical record')
                    payload = {'index': count, 'previous': head, 'event': record['event']}
                    expected = sha256(_canonical(payload)).hexdigest()
                    if record['index'] != count or record['previous'] != head or record['sha256'] != expected:
                        raise ValueError('ledger linkage mismatch')
                except (ValueError, TypeError, KeyError, UnicodeDecodeError) as e:
                    raise Refusal('ERR_PROVENANCE', f'ledger record {count} failed verification') from e
                head = expected
        return {'ok': True, 'count': count, 'head': head}

    def append(self, event: dict) -> str:
        if not isinstance(event, dict) or not isinstance(event.get('kind'), str):
            raise Refusal('ERR_PROVENANCE', 'event requires a kind')
        with _lock(self.filepath):
            verified = self.verify()
            payload = {'index': verified['count'] + 1, 'previous': verified['head'], 'event': event}
            digest = sha256(_canonical(payload)).hexdigest()
            encoded = _canonical({**payload, 'sha256': digest}) + b'\n'
            fd = os.open(self.filepath, os.O_WRONLY | os.O_CREAT | os.O_APPEND, 0o600)
            with os.fdopen(fd, 'ab', buffering=0) as f:
                written = f.write(encoded)
                if written != len(encoded):
                    raise Refusal('ERR_PROVENANCE', 'incomplete ledger append')
                os.fsync(f.fileno())
            return digest
