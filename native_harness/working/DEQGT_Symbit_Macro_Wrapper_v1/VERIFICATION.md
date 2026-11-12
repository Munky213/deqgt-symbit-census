# DEQGT Symbit Macro Wrapper — local verification record

**Date:** 2026-10-31. **Runtime:** CPython 3.13.5 on Linux x86_64; package target Python 3.10+. **No third-party runtime dependencies.**

**Test command:** `python -m unittest discover -s tests -v`.  
**Observed result:** `46:46 PASS` test methods. Additional deterministic randomized subcases are performed inside test methods: 200 mediant brackets, 100 unimodular state round trips, and 180 Bareiss determinant comparisons against direct permutation expansion.  
**Integration example:** `python -m examples.compatibility` — completed; original float result identical, Symbit recovered, ledger verified.  
**CLI evidence:** `evidence/demo-results.json`; audit event chain: `evidence/demo-ledger.jsonl`; test log: `evidence/test-run.txt`.

## Formal seats: input → operation → inverse → recovered → invariant

| Seat | Input | Exact operation | Inverse / recovery | Invariant |
| --- | --- | --- | --- | --- |
| 2D Symbit shear | `z = (113,226)`, `A=((1,1),(0,1))`, `b=(0,0)` | `Az+b=(339,226)` | `A⁻¹=((1,-1),(0,1))`, recover `(113,226)` | `det=1:1`; `AᵀΩA=Ω`; `0:1` each residual: PASS |
| Named mirror | `z=(5,13)`, `A=((0,1),(1,0))` | `(13,5)` | same mirror inverse returns `(5,13)` | `det=-1:1` explicitly named; non-symplectic orientation admitted separately: PASS |
| 4D trap | determinant `1:1`, non-symplectic shear | attempted symplectic admission | refused before transformation | `ERR_SYMPLECTIC`: PASS refusal |
| Non-unimodular map | `A=diag(2,1)` | attempted admission | refused before transformation | `ERR_DET`: PASS refusal |
| Mediant | parents `1:3` and `1:2` | pair sums produce `2:5` | parents retained, **not** inferable uniquely from child | both neighboring cross differences have magnitude `1:1`: PASS |
| Parent dress | `1:1` versus `2:2`, same value, alongside `1:2` | mediants `2:3` and `3:4` | both originals retained in output | denominator/source sensitivity preserved: PASS |
| Lattice encoding | original `1:3`, integer scale `10:1` | cell `3`, exact retained residue `1:30` | `3:10 + 1:30 = 1:3` | exact recovery PASS; default encoding without residual permission REFUSED |
| Text capture | text `'0.1'` | capture pair `1:10` | original text kept as source field | exact text semantics PASS |
| Binary64 capture | IEEE-754 bits `3fb999999999999a` | pair `3602879701896397:36028797018963968` | source bits retained for original representation | exact binary64 semantics PASS |
| Cross-door residual | text `1:10`, binary64 captured above | exact integer cross comparison | difference reduced to `1:180143985094819840` | nonzero source-boundary distinction PASS |
| Strict export | exact `355:113` | binary64 boundary assessment | output refused, exact residual booked | `ERR_EXPORT_TOL`: PASS refusal |
| Legacy observer | unchanged function returning float | function called once, result captured | same original result object returned | no source rewriting PASS; **no legacy inverse claimed** |
| Provenance | hash-linked JSON Lines | append, verify, tamper a record byte | read-only verifier refuses changed history | `ERR_PROVENANCE`: PASS |

## Tested guarantees and boundaries

- **Verified:** exact rational internal representation; declared affine integer reversibility; matrix determinant and symplectic checks; inverse recovery; explicit rejection of nonexact export; full-original-bit capture; append-only local hash chain integrity; availability-preserving observer behavior for exercised Python functions.
- **Not verified:** arbitrary external library call reversibility; whole-system conservation of energy; physical time-crystal analogies; a galaxy or biological model; any CNC/PLC real-time operational safety; unmeasured host-state recovery; concurrent network writes; robustness against a compromised actor who can replace the complete ledger and its trusted head.
- **Algebraic scopes:** `A` is a **discrete lattice transition matrix**, not automatically a differentiable Jacobian. A symplectic check is meaningful when the state is explicitly declared as canonical coordinates, and mathematical phase-volume preservation does not alone establish physical dynamical correctness.
- **3–6–9 scope:** digit-root cycles are exact base-ten modular arithmetic. They are recorded as separate pattern diagnostics, not promoted into physical conservation proofs.

## Provenance hashes of preserved originals

- `LegacyMacroBridge_2026-10-19_UNMODIFIED.py`: `88aa90a74b6db018b340539175aec645661fc33433fd31792367e16fe1cb7691`
- `Standard-Legacy-Native-Spec_UNMODIFIED.md`: `ef3f30a58a9892059c77f49e87870875c2c9b08f8767d519d0eef2506e9c020f`
- `Symbit-Agent-Whitepaper_UNMODIFIED.md`: `6f09502be5c1e90e3570bfc3c8e54c586fae70496f7c2dd02b322aa85618d4fc`

All copied input files match the source bytes, checked with SHA-256 before packaging. The package `MANIFEST.sha256` records every included source and evidence file; `verify_manifest.py` checks them offline.
