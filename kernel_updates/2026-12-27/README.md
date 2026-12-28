# Symbit geometry and retained-state compactness — candidate update 2026-12-27

Parent GitHub branch: fixes/joss-audit-2026-12-21, commit
f26bdc4edbe54ba850311e5f2bda3ba6e19a99e6. Main was
f8adbfbdf3bd3809f31652ae4caaa92262575c84 during review.
No historical native code or manifest entries are modified. New code is
an opt-in submodule, not a changed version tag or new DOI.

Credit: Hans Lee Simmons (DEQGT/Symbit design and requirements);
Grassmann (extension), Clifford (geometric product), Hestenes (rotors),
Legendre (conjugate variables), Bareiss/Sylvester (exact elimination),
al-Khwārizmī (restoration and balancing),
and Noether (symmetry and invariants in their respective conditions).
ChatGPT implemented the new candidate code and checks on 27 December
2026 under the author's direction; author sign-off is pending.

## Run

From the repository root:
```sh
export PYTHONPATH=native_harness/working/DEQGT_Symbit_Macro_Wrapper_v1
python -m unittest discover -s kernel_updates/2026-12-27 -p 'test_*.py' -v
python kernel_updates/2026-12-27/benchmark.py --out fresh-evidence
python kernel_updates/2026-12-27/replay_saved.py fresh-evidence
python kernel_updates/2026-12-27/energy_check.py fresh-evidence
python kernel_updates/2026-12-27/equation_benchmark.py fresh-evidence
```
Optional comparator: install python-flint 0.9.0 in an isolated environment,
then append --flint to the benchmark command. No extra runtime dependency
for the native module or standard-library replay. Use a fresh evidence
directory, not the historical receipt. The workflow is a proposed CI
configuration, not evidence of a successful remote run.

## Domain and invariants

1..4 orthogonal axes with metric signs ±1, positive blade identifiers
(1 is scalar), bounded 4096-bit integer arithmetic, bounded text and
wire inputs. Zero coefficients encode absent contributions; an all-zero
record may be preserved but is routed outside operational admission.
General geometric products and exterior products; normalized even
rotors must also pass vector-grade checks. No general arbitrary metric
or multivector inverse. Vector metric and scalar part of multivector
norm are separately checked. A rotor is not assumed a canonical
Hamiltonian map; 4096 independent strict Symbit shears check Omega.

Forward: raw coefficient x′ = R x reverse(R) and D′ = D d². Retain
common positive gcd factor g, encode x′:g and D′:g using exact checked
cancellation. Inverse reconstructs raw x′ from g, reverses sandwich,
cancels d⁴ exactly, reconstructs D from D′ and g. Frame, units, scale and
metric are retained. No original numerator is used as recovery oracle.
Two inputs 1:8 and 125:1000 can collapse to the same normalized state;
the retained g distinguishes them. The digest authenticates bytes only
against a trusted receipt, not the author, if an attacker can regenerate
the whole record. Persisted sequence binds each packet, index and previous
head. Source and transfer digests are SHA-256, not a claim of signed
hardware state or of a new Delta-512 implementation.

GEK candidate wire: GKS1 state header; ordered ±1 metric; unsigned
varints, positive denominator and scale, UTF-8 frame/unit, signed zigzag
coefficients; explicit D dense/S sparse tag; sparse presence mask.
Canonical encoder chooses the shorter coefficient form (ties dense).
GKT1 carries state and rotor witness, GKL1 carries source and payload
digests, GKC1 length-frames records and SHA-256 chain heads. Complete
stream sizes include all these bytes. Checked exact cancellation uses
integer quotient plus remainder verification; never float division.

Legendre bridge is restricted to regular symmetric integer quadratic
forms p=Mv, where retained denominator D represents both vectors.
For the tested positive-definite forms, 2L=vᵀMv:D² and
2H=2pᵀv:D²−2L. Recovery uses adjugate(M) and exact determinant
cancellation; singular, nonsymmetric and nonintegral source inverses
are refused. Sylvester/Desnanot–Jacobi residual tested separately.

No performance, universal compression, physical energy savings or
hardware safety certification is inferred from synthetic data.

See results.json, replay_stdout.txt, legendre_energy.txt and the
JOSS readiness audit accompanying this update.

## Equality and geometric completion anchor

Al-Khwārizmī's ninth-century algebra treats distinct positive types of equations
using restoration and balancing; see MacTutor,
https://mathshistory.st-andrews.ac.uk/Biographies/Al-Khwarizmi/ and Gouvêa,
https://doi.org/10.5948/UPO9781614442110.003. The modern integer implementation
uses two coefficient tuples ordered (unit, root, square) with original D and
scale. Add a common polynomial to restore negative terms at the modern signed
interface; remove common positive terms to balance. The difference polynomial
is invariant. The retained move permits exact source recovery. For the
historical example x²+10x=39, retain the geometric addition of area 25 to both
sides: (x+5)²=64; the positive root is 3. The completed-square solver admits
only this bounded positive-integer subfamily; other forms are classified, not
asserted solved. 4,096 restoration, 4,096 balancing and 2,048 completion cases
were recovered from persisted move records; 10,240:10,240 byte-identical.
Interpreting Bareiss row elimination through those old operation-names is a
research analogy requiring separate proof, not historical attribution.
