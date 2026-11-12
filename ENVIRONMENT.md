# ENVIRONMENT AND DEPENDENCY RECORD

## The rule

Every program in this package runs on the **Python standard library
only**. There are no third-party Python dependencies, no package index
installs, and no network access at run time.

## Recorded at this release (2026-11-11)

| Seat | Value |
|---|---|
| Python | 3.12.3 |
| System | Linux (kernel 7.0.0-44-generic, x86_64) |
| Python imports used across the package | stdlib only: `hashlib`, `json`, `os`, `sys`, `time`, `pathlib`, `fractions`, `itertools`, `random`, `base64`, `platform` |
| Test runner | `python3 -m unittest` (the suite reports "Ran 46 tests … OK"); pytest is **not** required and was not used |
| C++ exhibits | `framework_benchmark/handin_cpp_as_printed.cpp` and `framework_corrected/fixed_cpp_kernel.cpp` compile with `g++ -O0` (system g++ on PATH at this release); they are exhibits beside the Python seats, not load-bearing for any verdict |
| PowerShell exhibit | `native_harness/working/DEQGT_Symbit_Macro_Wrapper_v1/Invoke-DeqgtSymbit.ps1` rides as part of the original package's own manifest; it is not executed by any seat in this release |

## The original package's own environment seat

The native harness's source package carries its own environment record
at `native_harness/working/DEQGT_Symbit_Macro_Wrapper_v1/ENVIRONMENT.txt`,
and the 2026-10-31 run's at `native_harness/results/environment.json`.
Both stand as recorded; this file adds the release seat's environment
beside them, unmerged.

## Portability note

The seal verifier's entry point, `seal/seal_entry.py`, resolves its
seal entries under `~/workspace/deqgt` by design (it verifies the desk's
own sealed record in place). The fold implementation,
`seal/seal.py`, is path-free and importable anywhere. The Δ-512 test
vectors in `delta512_vectors.json` need no environment beyond any
Python 3 interpreter.
