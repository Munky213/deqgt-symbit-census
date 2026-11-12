# Review release notes — 2026-10-31 — v0.1.0

## Source preservation

- Historical `LegacyMacroBridge.py` is copied byte-identically to `provenance/LegacyMacroBridge_2026-10-19_UNMODIFIED.py`.
- The two supplied architecture documents are copied byte-identically into `provenance/`.
- No original files in the user's connected GitHub repository or Library were changed.

## Added implementation

- `deqgt_symbit/exact.py` — numerator/denominator-preserving exact pairs, explicit ratio reduction, exact mediants, integer power scaling, scaling with recoverable residual, dimension-tagged unit checks.
- `deqgt_symbit/symbit.py` — Bareiss pivot/remainder gate, determinant, unimodular matrix inverse, affine transformations, canonical symplectic test, exact inverse verification.
- `deqgt_symbit/bridge.py` — separate decimal text/binary64 input doors, strict/booked legacy binary64 export, conservative legacy observers, named admission/refusals, checkpoint discipline.
- `deqgt_symbit/ledger.py` — linked SHA-256 canonical JSON Lines, durable append, tamper detection, strict single-writer local lock.
- `deqgt_symbit/patterns.py` — 1–9 leading multiple digital-root patterns and Fibonacci/binary doubling diagnostics on a separate proof plane.
- CLI, PowerShell launcher, Python integration examples, tests, verification and reproducibility records.

## Deliberate departures from earlier historical bridge

- The original source uses `fractions.Fraction` throughout, while the new core retains exact *unreduced* input pairs to retain denominator dress; Fraction is limited to outbound binary64 conversion.
- New lattice encoding **refuses nonzero residual by default**; an override stores the residual needed to recover the original exact rational.
- Binary64 strict export refuses a nonzero residual unless the caller names an override, even when the host could accept a float.
- An initial implementation never silently treats a successful numerical identity as proof of a physical conservation law.

## Open before release

Licensing and publication approval; September-vs-October repository reconciliation; historical paper claims; machine/runtime-specific dependencies; environmental reproducibility beyond this standalone Python suite; independent peer review; external sign-off for any safety-critical deployment.
