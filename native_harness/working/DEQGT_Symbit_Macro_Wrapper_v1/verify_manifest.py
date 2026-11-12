"""Read-only SHA-256 file integrity audit. No changes to any file."""
from hashlib import sha256
from pathlib import Path
import sys

root = Path(__file__).resolve().parent
manifest = root / 'MANIFEST.sha256'
failures = []
for n, line in enumerate(manifest.read_text(encoding='utf-8').splitlines(), 1):
    if not line.strip() or line.startswith('#'):
        continue
    expected, filename = line.split('  ', 1)
    path = root / filename
    if not path.is_file() or not path.resolve().is_relative_to(root):
        failures.append(f'{n}: missing or unsafe path {filename}')
    elif sha256(path.read_bytes()).hexdigest() != expected:
        failures.append(f'{n}: SHA-256 mismatch {filename}')
if failures:
    print('FAILED:', *failures, sep='\n')
    sys.exit(1)
print(f'PASS: verified {sum(1 for x in manifest.read_text().splitlines() if x and not x.startswith("#"))} SHA-256 files')
