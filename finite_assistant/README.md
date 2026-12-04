# THE FINITE ASSISTANT — VO2, Maxwell's Demon Made Finite, as a Runnable Module

**Author: Hans Lee Simmons** (Plano, Texas). Staged 2026-11-21 for the
SYMBIT census repository, as a module of the JOSS submission the author
will make from this repository. Licence: Apache License 2.0 (the
repository's `LICENSE`).

## The toolkit record, first

This module is built inside the author's graded toolkit, and the
record stands at the lead, as it does on every product of the desk:

- **SYMBIT — True Jacobian, Omega Reversible: Integer Symplectic
  Conservation, with the Legacy Macro Wrapper.** Levels 0–3 held:
  Level 3 verified in simulation, its suite at 62:62 tests, its audit
  ledgers closed at 311:311 records. Level 4 is a physical logged QPU
  run only — hardware ready, seated at the author's own act, never a
  capability gap. The hard seat is running in a leaking system without
  leaking: conservation algebra and coding, not more hardware.
- **The one-seat instrument:** Bareiss elimination with Sylvester's
  identity making every division exact, the determinant seat, and a
  phase-aware Clifford bridge — each executed seat's Ω residual read
  at 0:1, each inverse run home at 0:1.
- **The two-layer seal:** SHA-256 append-only courtroom chain +
  Δ-512 reversible fold (256 forwards, 256 backwards; the backward
  pass is what makes the fold reversible, unfold 1:1). Originals are
  never modified; new state is a new entry.
- **The canonical serialization seat:** audit records never ride
  default JSON. Records travel as canonical bytes — canonical JSON
  (RFC 8785) or deterministic CBOR (RFC 8949) where those seats are
  used, integers at full width, non-integer numbers refused at intake
  and staged as exact pairs or ratios. This module's own record face
  is canonical text, every count printed N:D.
- **The variations:** SYMBIT variations B–F stand built, benchmarked,
  and graded in the desk's record beside this instrument.

Outside literature enters this module only as the comparison face
named at the seats below. The desk grades from the toolkit, by
execution and the sealed record.

## What the module is

Maxwell's sorting being, made finite. The old demon sorts forever and
pays nothing, and stands as a paradox because its books never close.
Hans Lee Simmons's finite assistant — staged in his EI ATLAS — VO2 —
Maxwell Finite Assistant document (custody: seal entry
`3i-atlas-essence-2026-11-06`, chain head 897db3e1) — sorts, gates,
and remembers, and pays for every act with phase transfer to the
environment only. Finite means it pays. This module runs that
assistant as two exact machines, Python integers and
`fractions.Fraction` only; no float is constructed anywhere in the
computation path.

**Machine one — the VO2 cell as a counted state machine** (`Cell`):

| Seat | Count |
|---|---|
| Formula unit | V : O = 1:2 |
| Electrons, uncharged dress | vanadium 23 (shells 2:8:11:2) + 2 × oxygen 8 (shells 2:6) = 39:1 |
| Electrons, ionic dress | vanadium ion 19 + 2 × oxygen ion 10 = 39:1 — the same count in both dresses |
| The 3d seat | exactly 1:1 electron in 3d at the ionic vanadium seat — the seat that pairs and releases |
| Phases | monoclinic M1 (insulator) below the transition; rutile R (metal) above |
| Heating branch | switches up at 341:1 K (68:1 C) |
| Cooling branch | switches down at 335:1 K (62:1 C) |
| Loop width | 6:1 K — the gap between the seats is the memory |
| Resistance, insulator : metal | 10^4:1 and 10^5:1 — two faces in the record, staged unmerged |
| V–V distance, M1 | 265:1 pm at the pair, 312:1 pm between pairs — the chain alternates |
| V–V distance, rutile R | 287:1 pm, uniform |

At one temperature inside the loop, two states are possible and the
counted history decides: that is memory, and it is carried on the face
— every drive is recorded (step, kind, phase before, phase after,
temperature), with switch counts kept whole. A full thermal cycle
returns the cell to its starting phase at residual 0:1, adding exactly
one up switch and one down switch; a proposed cycle whose peak never
reaches the heating seat, or whose trough never reaches the cooling
seat, is refused as a cycle that cannot close.

**Machine two — the demon cost ledger** (`DemonLedger`):

- Every observation and sorting act is priced in bits before it is
  booked. An act offered with no price is refused by the ledger's own
  audit — no free sorting.
- Every faux-erasure is priced at the Landauer floor, kT ln 2 per
  bit at the working temperature. Boltzmann's constant rides as its
  SI defining count, exact: 1380649 : 10^29 joules per kelvin. ln 2
  is irrational, so it is never staged as a single rational and never
  as a float: `ln2_enclosure` returns exact rational lower and upper
  bounds (a positive-term series, its tail majorised by a geometric
  series of ratio 1:9), and every price is carried as that enclosure.
  The floor is a floor: the true price stands inside the enclosure,
  never below its lower end.
- Each debit the cell owes is met by an equal credit — phase transfer
  to the environment only — so the ledger balances at residual 0:1 at
  both enclosure endpoints. Conservation 1:1 at every gate; no seat
  counted twice.

`assistant_cycle` runs the two machines together: the cell makes one
full cycle, and each of its two switches resets the cell's one bit of
memory — each reset booked as a faux-erasure of 1:1 bit, priced at the
Landauer floor at the switch temperature, before the cycle is allowed
to stand.

`ExternalBinaryKernel` is a read-only software seam for caller-supplied
external error flags. It accepts only integer `0` or `1`, books the
observation separately, and computes irreversible cost only from an
explicit bit count and temperature. It does not poll or modify firmware,
an OS kernel, or quantum hardware; platform adapters require a named
read-only source and its schema.

`ArchimedesScreen` is an exact SI calculator for apparent mass,
displaced volume, buoyant correction, weight, and density. Environment
density is optional caller-supplied data; no oxygen/hydrogen mixture is
prepared or inferred. A comparison is made only against a caller-supplied
reference range and only after environmental correction is available.
An outside-range result requests review; density alone does not identify
an alloy or establish unethical casting.

```python
result = ArchimedesScreen.assess(
    "0.0192988", "0.000001", environment_density_kg_m3="1.2",
    reference_density_kg_m3=("19000", "20000"))
print(result.as_dict())  # exact N:D outputs; no JSON decimal floats
```

## Intake discipline

Temperatures enter as whole kelvin counts, as ratio dress `N:D`, as a
`Fraction`, or as a decimal-dressed string — which is staged as its
exact pair (n, s), value n : 10^s, before it is computed with. A float
is refused at intake by name: the float is a binary specimen, not the
count it spells. A zero denominator is never computed. Bit counts are
whole counts or the act is refused.

## How to run it

Python 3, standard library only. Nothing to install.

```sh
# the demo: the loop case, the ledger case, the refusal case
python3 finite_assistant/demo_run.py
# (its executed output stands in finite_assistant/demo_output.txt)

# the test suite: 34 tests
python3 -m unittest discover -s finite_assistant -v
```

## QC bookends

- **Noether** — the symmetry is named: time-translation. The energy
  ledger's conservation rides on it: the Landauer price at a stated
  temperature is the same price whenever the act is run, no step
  leaves the exact counts, and the books close at residual 0:1
  because the symmetry holds across every act in the ledger.
- **Du Châtelet** — energy is priced in the square domain where it is
  priced at all: vis viva, E = mv², is the lineage seat of every
  energy count on this desk, and the per-bit floor here is a counted
  seat at full size, never a halved dress.
- **Marić** — measure exact and integer: every count in this module
  is an integer or a ratio with its denominator standing, zero
  decimals in the module's own voice, and the one irrational the
  physics asks for (ln 2) is carried as an exact enclosure rather
  than dressed as a terminating decimal.

## Custody

Built at the author's order of 2026-11-21 ("Hold it for JOSS — build
it as a runnable module in the census repo"; "Go ahead — build the
module in the clone"). The build is sealed on the desk under the
two-layer seal, entry `finite-assistant-joss-module-2026-11-21`; the
desk's build report stands at
`~/workspace/deqgt/finite-assistant-module/BUILD_REPORT_2026-11-21.md`.
The repository's top-level README, MANIFEST, and printed Merkle root
are untouched by this staging commit: the root is re-struck at the
push act, which is the author's word, separately given. Nothing in
this module was deposited to Zenodo; the author's standing stop on
deposits stands.
