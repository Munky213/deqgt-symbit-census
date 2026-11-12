# DEQGT Symbit Macro Wrapper v0.1.0

**Author and underlying DEQGT method:** Hans Lee Simmons.  
**Implementation:** a new, inspectable Python reference prototype prepared from the supplied Symbit white paper, Standard–Legacy–Native architecture, and historical `LegacyMacroBridge.py`.  
**Release status:** local review candidate. **Not deployed, published, or machine-safety certified.** Licensing and integration with the September repository snapshot remain open.

## Purpose and invariant

**LEGACY ↔ EXACT CAPTURE ↔ ADMITTED SYMBIT ↔ INVERSE ↔ VERIFY ↔ CONTROLLED EXPORT**

A Symbit here is a declared reversible affine map over an **integer lattice**:

`F(z) = A z + b`, with integer matrix `A`, integer state `z`, and integer bias `b`.

The admission check is a computed **Bareiss determinant** `det(A) = +1:1`. A separately named orientation-reversing mirror may have `-1:1`. A declared phase-space seat *also* requires `Aᵀ Ω A = Ω`, with canonical `Ω` and the `(q...,p...)` ordering. The inverse matrix is computed exactly over the integers, then applied to the transformed state. The round trip must produce **all `0:1` residuals**.

This proves the stated discrete linear algebra invariant for the provided matrix and state. It does **not** by itself prove that the host application, hardware, or a physical system conserves energy or is reversible.

## Quick start — standard Python library only

Use Python **3.10+**, from the extracted project directory:

```bash
python -m unittest discover -s tests -v
python -m deqgt_symbit demo
python -m deqgt_symbit capture '355:113'
python -m deqgt_symbit demo --ledger evidence/local-ledger.jsonl
python -m deqgt_symbit verify-ledger evidence/local-ledger.jsonl
python verify_manifest.py
```

The `demo` uses a **temporary audit ledger** unless you explicitly provide `--ledger`. No host application, repository, CNC controller, PLC, or external data is modified.

The PowerShell launcher `Invoke-DeqgtSymbit.ps1` does not require elevation and invokes the same local Python module; no PowerShell execution-policy change is required by this package.

## Integrating without disrupting existing software

```python
from pathlib import Path
from deqgt_symbit import AuditLedger, compatibility_observer

# Existing function and behavior do not change.
def legacy_formula():
    return float('0.1')

ledger = AuditLedger(Path('audit.jsonl'))
observed_formula = compatibility_observer(legacy_formula, ledger)
legacy_result = observed_formula()     # SAME float, same identity, no rewritten code
assert observed_formula.audit_status() == ()
```

`compatibility_observer` calls the legacy function **exactly once**, returns its original result, and re-raises its original exception. If the sidecar cannot record an observation, the legacy call still proceeds but the failure is exposed via `audit_status()` as `UNVERIFIED_LOG_FAILURE`. **The observation is not proof of reversible legacy execution.**

For **verified exact execution**, construct an `AuditLedger` and `MacroWrapper`, call `admit(...)` and then `transition(...)`, and examine its input, transform, inverse, recovery, determinant, and residual. The checkpoint is updated only after verified recovery and a successful ledger append.

## Capture and export contracts

| Boundary | Exact handling | Proof/rejection |
| --- | --- | --- |
| Decimal **text** `0.1` | exact `1:10` | original text retained |
| Existing binary64 for `0.1` | exact `3602879701896397:36028797018963968` | full 64-bit payload retained as hex |
| Compare both captures | cross products of integer pairs | reduced difference `1:180143985094819840` |
| Positive/negative zero binary64 | numerical `0:1`, **distinct original bit strings** retained | signed-zero representation preserved as evidence |
| Fixed-scale integer cell | exact only by default | nonzero remainder rejected (`ERR_LATTICE_RESIDUAL`) |
| Explicit quantization override | cell + **retained** exact rational residual | `recovered = original` |
| Binary64 export | **strict by default** | nonzero residual recorded then `ERR_EXPORT_TOL` |
| Explicit export override | full `(legacy float, exact pair, represented pair, residual, bits)` | NEVER a bare float from the export API |

No floats enter the integer/rational transform modules. `fractions.Fraction` and binary64 conversion appear **only at the legacy output boundary**. Bareiss is **fraction-free, not division-free**: every division is an exact integer quotient with a checked zero remainder.

### Difference between *ratio value* and *parent pair*

The pair `1:1` is value-equal to `2:2`, but their mediants with `1:2` are respectively `2:3` and `3:4`. The `ExactRatio` type therefore **does not silently reduce** the entered numerator and denominator; `.reduced()` is explicit. The mediant routine returns both parent pairs and their cross differences so that its construction remains attributable. The mediant is **not reversible from the child alone**: retaining the parent ledger is essential.

### Power scale and the 3–6–9 seat

`Power10.from_integer(1440000)` stores `{coefficient: 144, power10: 4}`, restoring the exact integer. `lead_multiples(3)`, `(6)`, `(9)` report the base-ten digital-root cycles `3,6,9`; `6,3,9`; and nine successive `9`s. `fibonacci_and_doubling` reports whole-count recurrences as exact colon pairs. **These are integer pattern diagnostics, not automatically a Jacobian invariant or evidence of a universal growth law.** Their proof plane is separate from the tested Symbit algebra.

## Named refusal behavior

`ERR_DEN_ZERO`, `ERR_NONFINITE`, `ERR_TYPE`, `ERR_PARSE`, `ERR_SCALE`, `ERR_LATTICE_RESIDUAL`, `ERR_ORDER`, `ERR_UNIT_MIX`, `ERR_MATRIX`, `ERR_SIZE`, `ERR_DET`, `ERR_SYMPLECTIC`, `ERR_INVERSE`, `ERR_EXACT_DIV`, `ERR_EXPORT_RANGE`, `ERR_EXPORT_TOL`, `ERR_PATTERN`, `ERR_LEDGER_LOCK`, `ERR_PROVENANCE`.

A refusal is an explicit **typed boundary**, not an implicit zero value. Zero itself still occurs in exact arithmetic as a matrix entry, additive identity, and verified `0:1` residual. Rejecting *every* mathematical zero would make the required matrix arithmetic invalid.

## Provenance, limitations, and safety

- Canonical JSON Lines entries carry a SHA-256 chain link; every integer in proof records is a **string**, avoiding number-parser ambiguity. The original files remain in `provenance/`, unmodified.
- Ledger writes use an exclusive **single-writer local file lock**, verify existing history before append, flush to disk, and refuse incomplete history. Do not delete `.lock` without investigating the original process. `verify` validates linkage; a trusted previously retained head is needed to detect truncation of the complete file, and SHA-256 does **not** authenticate authorship.
- The best-effort observer is for **non-disruptive diagnostics**. The strict API intentionally refuses unsafe export and non-invertible transformations. Never claim both unconditional no-disruption and a fail-closed mutation gate for the *same call*.
- Affine lattice mappings are not nonlinear Jacobians; unverified physical coupling, measurement uncertainty, numerical external libraries, hidden host state, OS operations, and hardware irreversible effects remain outside this prototype. This is **not** a transactional rollback of an arbitrary running application.
- Captured inputs and results may be confidential. Place local ledgers in appropriate access-controlled directories. The provided historical Symbit white paper contains author-specific provenance and should not be redistributed without review.
- `provenance/` contains supplied documents with historical figures, hypotheses, and preliminary safety claims. Keeping those sources does not independently validate their scientific conclusions or accident attributions.
- `MANIFEST.sha256` allows inspection of unchanged package bytes. It is an identity manifest, not a signature or an independent scientific validation.

## Review and release

This is a new **additive** implementation, not a destructive replacement of `LegacyMacroBridge.py`. It is not reconciled against the complete September DEQGT repository. Unseen October runtime modules, parameter tables, host APIs, and machine integration interfaces still require independent reconciliation and integration tests before any reproducible runtime release or Zenodo publication claim.

See `VERIFICATION.md`, `INTEGRATION.md`, `RELEASE_NOTES.md`, and `MANIFEST.sha256`.
