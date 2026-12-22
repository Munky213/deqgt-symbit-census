# The Proof Ledger and the Proof Observable System

Two files carry the evidence spine of this repository:

- **`PROOF_LEDGER.md`** — the append-only ledger of every proof seat
  the program holds: the claim, the instrument, the executed count,
  the residual, the seal head or source, the custody class, and the
  status. Three honest status classes, no others: **STANDS**
  (executed, residual closed), **PERFECTING** (executed, under
  active refinement), **OPEN** (commissioned, unexecuted — printed at
  full size, never dressed as a result).
- **`proofs/`** — the observable system that makes every ledger seat
  re-executable or custody-verifiable by any reader.

## How they fit together

The ledger is the claim; the system is the observation. Every ledger
line names the runner that observes it, and every runner prints the
seat's name, its executed count, its expected count, its residual,
and its verdict. A reader who trusts neither file can run the seat
and watch the count close — or watch it fail.

**The law of the system:** a checker that prints a failure and exits
zero is a defect. An independent audit of this repository (ChatGPT,
2026-12-10) found exactly that defect class in two standalone
checkers, which computed their verdicts and discarded them. In this
system every verdict is asserted: `run_all_proofs.py` exits nonzero
if any seat FAILs, and only then. Harnesses that print without
asserting are parsed for their printed counts, and the counts are
asserted by the runner — the harness's exit code is never the
evidence.

## Running the seats

The whole suite, from anywhere:

```
python3 proofs/run_all_proofs.py
```

It prints the per-seat verdict table and a summary line, and books
its own wall time. A full run on the author's desk stands in
`proofs/SUITE_RUN_2026-12-10.txt`.

One seat at a time — every module is its own runner and exits
nonzero on its own failure:

```
python3 proofs/seat_bareiss.py        # seats 4 and 5
python3 proofs/seat_modular_lane.py   # seats 6 and 7
python3 proofs/seat_lean.py           # seats 16-21
```

Seats that cannot run inside this repository — another house's
audit, a quantum processor's counts, desk-side custody files — carry
**observer stubs** (`proofs/seat_stubs.py`, `proofs/seat_open_seats.py`).
A stub verifies the custody digests the ledger carries and prints
`NOT RUNNABLE HERE` when the custody seat does not stand on the
reader's machine. Custody verified; execution not claimed. A digest
mismatch is a FAIL everywhere in this system, stubs included.

## Seat classes and the release-claim scope (2026-12-21)

Every seat is booked in one of two classes, printed beside its
verdict by the runner and counted separately in its summary:

- **PUBLIC CORE** — the instrument stands in this repository and the
  seat executes from the repository alone (seats 1–5, 7–10, 12–14,
  31–32, 34 and 40–43 as observed against the tree, subject to the open items below).
- **OPTIONAL EVIDENCE** — the instrument or record stands at a
  custody seat on the author's desk: seats 6, 11, 15–30, 33. These
  seats are evidence, not public executions, and no release claim
  may spend them as public results.

The verified release claim of this repository covers the PUBLIC
CORE seats only. Two scoping fences ride with it, stated plainly:
the Rhind engine revision (seat 34) stands **outside** the verified
release claim — the engine file is not in custody, only patch
instructions are prepared, and no revision can be struck against an
absent file; and the CI seat (32) is staged as a workflow file in
the tree and stands OPEN until the workflow has run on the public
repository under the author's Workflows permission.

## Appending a seat (the append-only law)

The ledger grows by new lines only:

1. A new seat is a new numbered line, appended at the end, carrying
   the full field set: claim, instrument, executed count, residual,
   seal or source, custody class, status, and its runner.
2. A correction is a new line that names the line it replaces and
   states the executed evidence for the change. The replaced line is
   never edited and never deleted — the record of what was claimed,
   and when, is part of the evidence.
3. A seat's status moves only by execution: OPEN becomes STANDS when
   its commission is executed at residual 0:1; PERFECTING becomes
   STANDS when its refinement closes. A status change is itself a
   new line.
4. Every new or corrected seat ships with its runner in the same
   addition. A ledger line without an observing runner is a claim
   without an instrument.

## The JOSS seat

The journal paper for this software is a **living ledger**: it is
updated whenever a discovery bridges a seat in, and this proof
ledger is its evidence spine. Every number the paper carries stands
on a ledger line, and every ledger line stands on a runner a reader
can execute. The perfection work this ledger records — the asserting
runners, the renamed fork, the domain-separated Merkle seat, the
modular lane — is the work that stands between the release and the
submission.

The submission itself stands at the eligibility line the ledger
books as its seat 31: the repository first stood public on
2026-11-12; six months of public history complete on 2027-05-12 on
the desk's face, the first day past the line 2027-05-13 on the
auditor's face — the two faces carried unmerged, one line read from
its two sides. The submission stands past that line, on a ledger
whose every seat a reviewer can run.

## Custody classes

- **[A]** — the published record: the seat stands in the repository,
  its sealed entries, or its deposits, as any reader can find it.
- **[D]** — a desk derivation: executed and sealed in the author's
  record, the derivation shown.
- **[H]** — Hans's construction: a seat the author built and named,
  carried at its own size, never laundered into a source's result.

Zero decimals throughout: every figure in the ledger and in the
runners' output rides as an integer or an exact ratio.

## Public modular benchmark — 2026-12-21

From the repository root with Python 3.12:

```sh
python3 framework_corrected/reviewer_modular_census.py
python3 proofs/seat_modular_lane.py
```

Seat 7 keeps the 304 and 102 bundled cases. Seats 40–42 add 927
new reproducible cases in three separately graded families: dense,
singular, and row-swapped triangular matrices. Each determinant is
checked by modular computation, exact Bareiss, and an independently
implemented rational-elimination oracle. The row-swapped family also
has a determinant from the signed product of the original diagonal.
Seat 43 deliberately offsets the expected determinant by one for
each of those same 927 matrices. Do not count those challenges as
another 927 distinct matrices. A wrong result exits nonzero.

Seat 6 is the historical widened-fixture replay. When the original
fixture is available with verified provenance it can be placed at
`framework_corrected/fixtures/widened-bareiss-927.json`; until then,
the public runner prints NOT RUNNABLE HERE rather than PASS. A
present, incorrect or malformed fixture fails. The new cases are
not the historical fixture, even though the sample sizes match.

## Affine shear and Tesla clock addendum

See [the derivations and replay commands](docs/AFFINE_SHEAR_AND_TESLA_CLOCK.md)
for public seats 44 and 45. These tests distinguish associativity,
symplecticity, exact record recovery, and the historical patent evidence.
