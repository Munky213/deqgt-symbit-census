# THE CENSUS POPULATIONS — stated precisely, with the dedup rule

The census behind this package counts several different populations.
Per the governing law adopted in the dossier's supplement (seat S-3),
the populations are kept separate everywhere: **executions**,
**distinct matrices**, **distinct states**, and **state-space
cardinalities** are different nouns, no total is ever formed across
populations, and a cardinality is never spent as an execution count.

## The dedup rule

Repeated executions of one matrix count as **executions**, never as
distinct matrices. A run that records 302 cases over exactly 3 distinct
Jacobian matrices (the first student's independent checker, 2026-11-10)
is booked as 302:1 executions **and** 3:1 distinct matrices — printing
either number as the other is the precise error this rule exists to
prevent.

## The populations, seat by seat (counts as sealed)

| Seat in this package / record | Population | Count |
|---|---|---|
| Symbit cube v45 (bench-v45-2026-10-06) | STATE-SPACE CARDINALITY — possible states, counted, **not visited** | 43252003274489856000:1 states at 66:1 bits; the map's bijectivity is a property verified of the map, not a visit to each state |
| Gnomon seats — three, never merged (corrected 2026-12-21) | CASES at three distinct seats | (i) 2050:1 cases: the bridge harness replication of 2026-11-07 (`gnomon_test_case_count: 2050` in the bridge record's `harness_replicated_results.json`) — standalone independent checks, not the repo runtime; (ii) 514:1 exact round trips: the B-007 biosensory package run (1:1 source case + generated cases n = 1:1 through 513:1; roundtrip residual 0:1) — a different run from seat (i), and the earlier printing of the two counts on one line conflated them; (iii) the repo runtime `gnomon/desk_execution.py` prints its own case counts 10000:1, 10000:1, 10001:1, 10001:1 — a third seat again |
| Paired lattice census | EXECUTIONS over ordered pairs | every ordered pair with both seats from 1:1 through 360:1 |
| 512-state integer bijection census (`framework_benchmark/bench_ca.py`) | DISTINCT STATES, all executed | 512:1 states, round trips exact, two implementations |
| Bareiss stress census (`framework_benchmark/`, corrected in `framework_corrected/`) | EXECUTIONS over DISTINCT MATRICES (corrected 2026-12-21) | 908:1 determinant executions over **906:1 distinct matrices** per implementation — two inputs in the corrected fixture occur twice each (((−6, 6), (6, −4)) and ((−6, −5), (4, 0)), both from the seeded generation), so the earlier printing of 908:1 as the distinct count does not stand; as printed 829:1 pass with 79:1 fails (all 79 the unbooked row-swap sign), corrected 908:908 executions — the two states stand unmerged |
| Resultant gate (resultant-symbit-gate-2026-11-07; not in this package) | PAIRS tested | 3025:3025 pairs, three roads plus brute force |
| Twelve-field sweep | FIELDS reviewed — a literature census, not executions | 12:1 fields: READY 4:1, BRIDGEABLE 7:1, SEAT ONLY 1:1 |
| Shear long-runs | EXECUTION CYCLES | 10^6 cycles × 3:1 trials; 2 × 10^7 cycles out and back |
| Janus leapfrog faces | EXECUTIONS | 6:1 faces × 10000:1 steps |
| Native harness (`native_harness/`) | EXECUTIONS recorded as ledger records | 311:311 records across four ledgers (5:1 + 102:1 + 102:1 + 102:1), verified record by record in this repository (proof seat 9) and regenerated clean at 311:311 (306:1 native + 5:1 demo) by two houses. The 316:1 face is reconciled, not merged (2026-12-21): a second demo run against the SAME demo ledger appends the same five event payloads again (306:1 + 10:1 = 316:1), indices and links advancing — reproduced on a scratch copy by both houses; the historical 316:1 file itself is not in custody. Package test suite: 62:62 at HEAD f8adbfbd; 67:67 after the 2026-12-21 preflight regression tests (history in `proofs/seat_native_suite.py`) |
| Wrapper benchmark + repair (`macrowrapper/`, seats sealed 2026-11-09 / 2026-11-10) | EXECUTIONS per seat, as printed in their records | per-seat step, addition, and transition counts; repair invariant checks 400000:1 (checks — their own population) |
| Float-lane censuses (dossier Part B.3) | DISCREPANCY CASES — the substrate's population, fenced from the claim | as sealed in the dossier, unmerged |

## What the claim counts

The claim's own noun is: **individually executed integer symplectic
Jacobians** — executions, each with its Ω residual read at 0:1 and its
inverse run home at 0:1. The earliest sealed entry holding all three
seats together is named in `README.md` (gnomon-symbit-bridge-2026-11-07).
No other population in the table above is the claim's population, and
none is added to it.
