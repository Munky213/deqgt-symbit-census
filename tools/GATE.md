# The Exact Checker Gate

One entry point — `python3 tools/run_gate.py` — runs this repository's
existing exact checkers, reports each seat **by name** with the count
from that checker's **own printed output**, and exits nonzero when any
seat fails. The workflow at `.github/workflows/symbit-gate.yml` runs
the gate on every push and every pull request.

The gate wraps the checkers. It edits no checker, re-implements no
check, and alters no checker's output. Where a checker prints its
verdict without asserting an exit code — the exact defect the ChatGPT
independent audit found in this tree — the gate reads the printed
count and supplies the assertion itself. The checker's own words are
the evidence at every seat.

## Seat inventory — every executable in the tree, accounted for

### Gate seats (run and asserted by the gate)

| # | Seat | Checker | How it reports |
|---|------|---------|----------------|
| 1 | Gnomon founding execution | `gnomon/desk_execution.py` | Prints per-seat PASS lines and an OVERALL line; assert-backed |
| 2 | Corrected Bareiss stress | `framework_corrected/fixed_bareiss_stress.py` | **Print-only**: prints `908 pass, 0 fail, 908 total`, exits zero either way |
| 3 | As-printed Bareiss stress (preserved) | `framework_benchmark/bench_bareiss_stress.py` over `handin_python_as_printed.py` | **Print-only**: the preserved historical face is 829:908 pass, 79:1 fail, sign-only 79 of 79; the seat passes on that face, reproduced whole |
| 4 | Reversible automaton | `framework_corrected/fixed_ca_check.py` | **Print-only**: prints its grade lines and discards its own booleans |
| 5 | Modular lane proof census | `framework_corrected/test_modular_bareiss.py` | **Print-only** totals (1333:1333 exact; widened census 927:927). **The harness is absent from this tree** — it stands in the OAERT solve record and the desk staging tree and has never been committed here, so the gate reports this seat NOT FOUND and fails |
| 6 | Native macro-wrapper suite | `unittest discover` in `native_harness/working/DEQGT_Symbit_Macro_Wrapper_v1/tests` | Self-asserting exit code; printed count reported as printed (62:1 tests in this tree) |
| 7 | Finite assistant suite | `unittest discover` in `finite_assistant` | Self-asserting exit code; printed count reported as printed (34:1 tests in this tree) |
| 8 | Wrapper manifest audit | `native_harness/working/DEQGT_Symbit_Macro_Wrapper_v1/verify_manifest.py` | Self-asserting exit code; read-only SHA-256 audit of the wrapper package against its own manifest |
| 9 | Proof observable system | `proofs/run_all_proofs.py` | Self-asserting runner over 16:1 seat modules and 34:1 ledger seats (ledgers 311:311, Δ-512 vectors 4:4, the Merkle property seat, elemental 118:118 and 17:17, CBOR 6:6, Lean custody, Franklin, Luo Shu 9:9, the observer stubs, and the open seats 31:1–34:1). Its per-seat table is its own evidence; the gate reports its verdict whole |

### Not gate seats, by class

- **Generators** — `native_harness/run_native.py` and
  `native_harness/package_results.py` write the result files they
  report on. A gate must not manufacture its own evidence; their
  outputs are verified read-only at proof seat 9:1 (native ledgers).
- **Demos** — `finite_assistant/demo_run.py`,
  `macrowrapper/demo_run.py`,
  `framework_corrected/fixed_python_reference.py`. They show the
  machinery; they assert no verdict.
- **Benchmark and exhibit harnesses** — the printed faces of the
  hand-in audit, carried as custody exhibits:
  `framework_benchmark/bench_core.py`, `bench_ca.py`,
  `bench_base32_and_L.py`, `handin_cpp_as_printed.cpp`, and
  `framework_corrected/fixed_base32_check.py`, `fixed_face_check.py`,
  `fixed_cpp_kernel.cpp`, `mad_reconstruction_attempt.py`.
  The seats that grade their corrected counterparts are gate seats
  2:1–5:1 and proof seats 4:1–8:1.
- **Tools** — `merkle_root.py` (its anti-malleability property is
  executed at proof seat 12:1) and `seal/seal.py` /
  `seal/seal_entry.py` (the two-layer seal instruments; this
  repository carries no seal entries tree for them to verify).

## The gate's first report on this tree

Run on the tree this change branches from (main at f8adbfbd), the
gate exits 1:1 — **6:1 seats PASS, 3:1 do not** — and every
not-passing seat is a fact about the current tree that no file in
this change touches:

- Seat 5:1, NOT FOUND — `test_modular_bareiss.py` has never been
  committed, so proof seats 6:1 and 7:1 inside seat 9:1 fail on the
  same absence.
- Seat 8:1, FAIL — the wrapper manifest audit prints its own verdict:
  one mismatch, `pyproject.toml` at manifest line 24:1.
- Seat 9:1, FAIL — the proof observable system's own verdict stands:
  34:1 seats observed, PASS 27:1, FAIL 4:1, OPEN 3:1. Its failing
  seats are 2:1 and 3:1 (its runners carry the staging tree's counts,
  46:1 and 29:1, against this tree's own 62:1 and 34:1 — the gate's
  seats 6:1 and 7:1 report the suites' own verdicts, OK at both
  counts, and the two faces stand unmerged, as ledger seat 3:1's own
  fence already keeps them) and 6:1 and 7:1 (the absent harness,
  above).

One designed change rides with the workflow's arrival: proof seat
32:1 (CI workflows) was written to observe exactly this event. With
no workflows directory it reads OPEN; with this change present it
reads PASS, in its runner's own words, "the world changed; the
ledger gains a correction line." That correction line is the
author's to strike in PROOF_LEDGER.md — this change does not edit
the ledger.

## Failure proof (executed, then discarded)

In a throwaway copy of this tree, one character of the as-printed
seat's input fixture was broken — the subtraction in the hand-in
Bareiss update at `framework_benchmark/handin_python_as_printed.py`
line 38:1 struck as an addition, in the copy only. The harness,
unmodified, printed in its own unchanged form `50 pass, 858 fail,
908 total` and the sign-only line `46 of 858` — and exited 0:1,
the print-only defect in its purest form. The gate, run in the same
copy, named the seat FAIL with the checker's own printed count
(50:908 pass, 858:1 fail, sign-only 46 of 858) and exited 1:1.
The copy was discarded; no file in this repository carries the break.

## The fences

- No checker verdict is changed by this change; the gate reports
  verdicts, it does not make them.
- No sealed record is changed: PROOF_LEDGER.md, the ledgers, the
  seal instruments, and every existing file stand byte-for-byte as
  they stood. This change adds three files and modifies none.
- The gate is not green on arrival, and it is not dressed as green.
  A gate that passes by omitting the failing seats would be the
  silent loss it exists to kill.
