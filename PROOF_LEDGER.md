# THE PROOF LEDGER — DEQGT / SYMBIT

**Author: Hans Lee Simmons.** This ledger is the evidence spine of the
program: every proof seat the program holds, one line per seat, built
from the desk's sealed record only. It is the thing being perfected
before the JOSS submission, and it is append-only: new seats arrive as
new lines; corrections arrive as new lines naming what they replace;
no line is ever edited or erased. The companion system that makes
every line observable — any reader re-executes a seat and watches it
pass or fail — is `proofs/` (see `PROOFS_README.md`).

Custody classes: **[A]** primary or published record · **[D]** desk
derivation, executed · **[H]** Hans's construction or ruling.

Status classes, three, honest: **STANDS** — executed, residual closed.
**PERFECTING** — executed, under active refinement. **OPEN** —
commissioned, unexecuted, carried at full size and never dressed.
A refusal the record books on a seat (a diagonal that does not close,
a dress claim that does not stand) is printed on that seat's own line.

Counts are exact ratios. No decimal stands in this ledger.

## The seats

| # | Seat (claim) | Instrument | Executed count | Residual | Seal head / source | Class | Status |
|---|---|---|---|---|---|---|---|
| 1 | Gnomon founding seat: an executed integer symplectic map, its Ω residual read at 0:1 and its inverse run home at 0:1, in one entry — the earliest qualifying entry of the census ladder | `gnomon/desk_execution.py`; runner `proofs/seat_gnomon.py` | output byte-identical to the sealed output | 0:1 | seal entry `gnomon-symbit-bridge-2026-11-07`, chain head `4d06881da7d93dc967d72c8a5d155d771be1054e0f71e41c91e4724122b6070a` | [D] | STANDS |
| 2 | Native macro-wrapper suite: the Symbit package's unit tests pass whole | `native_harness/working/DEQGT_Symbit_Macro_Wrapper_v1` test suite; runner `proofs/seat_native_suite.py` | 46:46 tests | 0:1 | repository `native_harness/`; re-executed at the desk 2026-12-10 | [D] | STANDS |
| 3 | Finite Assistant suite: VO2 hysteresis as a counted state machine and the demon cost ledger, balance residual 0:1 | `finite_assistant/` test suite; runner `proofs/seat_finite_assistant.py` | 29:29 in this staging tree; 34:34 in the release record — both faces stated, neither merged | 0:1 | repository `finite_assistant/` (staged 2026-11-21 for the JOSS submission) | [D] | PERFECTING |
| 4 | Corrected Bareiss determinant stress: the fraction-free determinant closes on every case | `framework_corrected/fixed_bareiss_stress.py`; runner `proofs/seat_bareiss.py` | 908:908 pass, 0:1 fail | 0:1 | repository `framework_corrected/FIX_OUTPUT.txt` | [D] | STANDS |
| 5 | Historical Bareiss seat, preserved unrevised: the as-printed routine fails on the unbooked row-swap sign, and the failure is kept, not erased | `framework_benchmark/bench_bareiss_stress.py` over the hand-in code as printed; runner `proofs/seat_bareiss.py` | 829:908 pass, 79:908 fail — all 79:79 sign-only | the 79 failures are the seat | repository `framework_benchmark/BENCH_OUTPUT.txt`; `RECONCILIATION.md` | [A] | STANDS (as a preserved historical seat) |
| 6 | Widened Bareiss census: 128-bit and arbitrary-precision runners agree whole; the staged 64-bit runner is disqualified where it wraps | cross-language census (Rust i128, C++ __int128, Python int); runner `proofs/seat_modular_lane.py` re-runs the fixture census through the lane at seat 7 | 927:927 (staged 64-bit runner 924:927, disqualified at cases 923:1–925:1 of the catch record) | 0:1 | desk audit record 2026-11-26; fixture `symbit-platform-native-2026-11-13/fixture.json` | [D] | STANDS |
| 7 | The modular lane: exact determinants through parallel 31-bit prime lanes with Garner CRT reconstruction — the 128-bit ceiling is a scale climbed by lanes, not a wall (Hans's ruling, executed 2026-12-10) | `framework_corrected/modular_bareiss.py` + `test_modular_bareiss.py`; runner `proofs/seat_modular_lane.py` | 1333:1333 exact (927:927 census re-run; 304:304 at n = 8:1 and the 255:1 entry bound, where a wrapped signed-128 witness errs on 1:304; 102:102 at n = 16:1) | 0:1 | seal entry `oaert-open-seats-solve-2026-12-10`, chain head `22a50317540f08bc92ec9faa5a024e86890370399e5415a4b4e384a8ddc099be` | [D] | PERFECTING (landed 2026-12-10; rides this addition to the repository) |
| 8 | Reversible automaton: the even, odd, and full-cycle step forms are bijective over the full state space, round trip exact | `framework_corrected/fixed_ca_check.py`; runner `proofs/seat_ca.py` | 512:512 states, each of 3:1 forms; fixed points 64:512, 64:512, 8:512 | 0:1 | repository `framework_corrected/` | [D] | STANDS |
| 9 | Native ledgers: the append-only ledgers regenerate byte-identical; the census tally is fenced as the desk's internal tally | `native_harness/` results and chain heads; runner `proofs/seat_native_ledgers.py` | 102:102 records in each of 3:1 ledgers, 5:5 in the demo ledger, 311:311 in total — the tally stands unverified in public custody; public regeneration reached 306+10 records | 0:1 | repository `native_harness/results/independent-ledger-check.json` (chain heads per ledger) | [D] | STANDS (at the fenced size stated) |
| 10 | Δ-512 test vectors at the canonical seat: the 8-word ARX Feistel of the specification folds and unfolds exactly | `seal/seal.py` against `delta512_vectors.json`; runner `proofs/seat_delta512.py` | 4:4 vectors (zero block; one-through-eight; all-ones; the gnomon entry's seal block end-to-end) | 0:1, unfold 1:1 | repository `DELTA512_SPEC.md`, `delta512_vectors.json` | [D] | STANDS |
| 11 | The Δ-512 fork, closed by naming: the benchmark script's SHA-256 Feistel fold is a different algorithm from the specification's ARX fold and is renamed SHA256-Feistel-40 in a new revision; the two seats are unmerged | revised benchmark script (new revision beside its original); runner `proofs/seat_merkle.py` custody-verifies the revision | rename proven behaviour-neutral by staged re-execution: Bench 6 chain head and Merkle root unchanged by the rename alone; both folds round-trip at 0:1 | 0:1 | seal entry `oaert-synthesis-fix-2026-12-10`, chain head `1c0e920ea714627b0f805d44116ebb051db7b49e171505377730a00eadd342aa`; revised file SHA-256 `5899ab1c52ed8b890d27243d66118a0ec4f5f232b59c34cab4aba890477e5d58` | [D] | PERFECTING |
| 12 | Merkle domain separation: the odd-node duplication malleability (the CVE-2012-2459 form) is killed in the revised Bench 6 — the forged list no longer reaches the same root; the repository's own `merkle_root.py` already promotes the odd leaf unchanged and never duplicates | revised `merkle_root_hex` (RFC 6962 form: 0x00 leaf, 0x01 node, odd node promoted); runner `proofs/seat_merkle.py` | the old collision reproduced in the original code; in the revision root([t1,t2,t3]) = `92457829…` against root([t1,t2,t3,t3]) = `dae1c06c…` — distinct; revised Bench 6 root `e34fcd2499fd1a18343d5eff15ef94b9652fb0a4fb17bd1476f8d995d7c9026a` | 0:1 | seal entry `oaert-synthesis-fix-2026-12-10`, chain head as seat 11 | [D] | PERFECTING |
| 13 | Elemental bookkeeping identities: every element's neutral-to-monocation step and its inverse close — formal bookkeeping only; physical validation NOT RUN, printed on the seat's face | electron-memory harness `benchmark.py` (RDKit element seat); runner `proofs/seat_elemental.py` | 118:118 identities | 0:1 | seal entry `chatgpt-evidence-benchmark-2026-12-10`, chain head `cf35151d8c3e1e3ed30a5dc98f028d05247a4a794bc571553176544f8f2d355e`; re-executed at the desk 2026-12-10 | [D] | STANDS (formal bookkeeping; the fence rides the line) |
| 14 | Reaction stoichiometries: the integer-balanced equations close on atoms and net charge | the same harness; runner `proofs/seat_elemental.py` | 17:17 equations | 0:1 | seal entry as seat 13 | [D] | STANDS (formal bookkeeping; the fence rides the line) |
| 15 | Zero-drift CBOR manifest: deterministic RFC 8949 transport (Tag 2:1/3:1 bignums, Tag 30:1 rationals, zero floats, no JSON) arrives whole | `symbit_cbor_lossless_verifier.py` (hand-in dossier, desk-audited by execution); runner `proofs/seat_cbor.py` | 6:6 seats; payload 4742:1 bytes; round-trip byte mismatch 0:1; Δ-512 fold mismatch 0:1 | 0:1 | seal entry `gemini-zero-drift-dossier-audit-2026-12-08`, chain head `9d03edd89ea1042ced3b50a5f018d918a0a64c2f21d29e140178601e77959602`; manifest SHA-256 `821865b5ce7b2abdd14d4b9e8bca63f3bad1d888967624bb929ccd10272039ca` | [A] | STANDS |
| 16 | Lean theorem 1 — `boris_cayley_unitary_universal`: the universal Boris–Cayley identity, kernel-checked | Lean 4.35.0, pure core, `SymbitInvariants.lean` (solved seat); runner `proofs/seat_lean.py` | compiles clean, exit 0:1 | 0:1 | seal entry `lean-rfc3161-solved-2026-12-09`, chain head `e54881ed2bcd7cd52149f02eaa9045a0ff5ff28a627a8aaead180c7f0fe7a813`; solved file SHA-256 `7f96abb6abaf9cb1039145b99e23a1c5bbc223753d9569000510871a69ccab3f` | [D] | STANDS — on axioms [propext] only; the hand-in's "zero axioms" dress for this theorem DOES NOT STAND (core's own Int ring lemmas carry propext, probed lemma by lemma) |
| 17 | Lean theorem 2 — `rotor_3_to_8_zero_residual` | the same file and runner | compiles clean | 0:1 | seal entry as seat 16 | [D] | STANDS — no axioms |
| 18 | Lean theorem 3 — `rotor_355_to_113_zero_residual` | the same file and runner | compiles clean | 0:1 | seal entry as seat 16 | [D] | STANDS — no axioms |
| 19 | Lean theorem 4 — `janus_det_is_one` | the same file and runner | compiles clean | 0:1 | seal entry as seat 16 | [D] | STANDS — no axioms |
| 20 | Lean theorem 5 — `janus_roundtrip_universal`: the round trip holds universally | the same file and runner | compiles clean, exit 0:1 | 0:1 | seal entry as seat 16 | [D] | STANDS — on axioms [propext] only; the "zero axioms" dress for this theorem DOES NOT STAND, as seat 16 |
| 21 | Lean theorem 6 — `scaled_hilbert6_bareiss_det`: the kernel itself evaluates the determinant 2435091120:1 (the pasted `partial def` could never reduce; the solved seat is a total, fuel-bounded loop) | the same file and runner | compiles clean; determinant 2435091120:1 by kernel `rfl` | 0:1 | seal entry as seat 16 | [D] | STANDS — no axioms |
| 22 | Franklin's 8:1 square (his letter to Collinson): rows, columns, halves, blocks, and the bent-diagonal class close at the constant | desk execution `franklin_squares.py` + `franklin_bent.py`; runner `proofs/seat_franklin.py` | permutation of 1:1–64:1; rows and columns 260:1; halves 130:1; wraparound 2:1-blocks 130:1 at 64:64; bent class 260:1 at 32:64 per orientation, interleaved class at 196:1 and 324:1 — **straight diagonals 228:1 and 292:1: DO NOT STAND as magic** | 0:1 on the closing seats | seal entry `benjamin-franklin-benchmark-2026-12-10`, chain head `59e7640b96693c482f45da615a6e7e89a8588a9388a9889311b8b08b93d55dc6` | [A]/[D] | STANDS (with the refusal on its face) |
| 23 | Franklin's 16:1 square: the same discipline at the larger constant | the same execution; runner `proofs/seat_franklin.py` | rows and columns 2056:1; halves 1028:1; every 4:1-window 2056:1 at 169:169; every 2:1-block 514:1; bent class 2056:1 at 128:256 — **straight diagonals 1928:1 and 2184:1: DO NOT STAND as magic**; corners-plus-centre closes at the half constant only | 0:1 on the closing seats | seal entry as seat 22 | [A]/[D] | STANDS (with the refusal on its face) |
| 24 | Luo Shu 3:1 square: the rotational inverse recovers the square whole | `luo_shu_inverse_verify.py` (evidence-package harness); runner `proofs/seat_luo_shu.py` | 9:9 cells recovered; invariants 8:8 | 0:1 | evidence package, seal entry as seat 13 | [A]/[D] | STANDS |
| 25 | The anti-symplectic seat (a negative proof, kept): Franklin's 180° rotation is bijective and unimodular yet anti-symplectic — P^T Ω P = −Ω, det P = +1:1, P² = I — so bijectivity does not prove symplecticity | exact integer execution; runner `proofs/seat_franklin.py` | the full 64:64 form test | 0:1 | seal entry as seat 11 (fix-run census seat 17:1) | [D] | STANDS |
| 26 | ChatGPT's independent audit of SYMBIT v1.0.0, at its executed subset: an outside house ran the release on its own hardware and its counts returned whole — no house certifies itself | the auditor's bundle and replay, re-executed at the desk; observer stub `proofs/seat_stubs.py` verifies the bundle's custody digest | bundle SHA-256 identical to its printed digest; Bareiss 908:908; independent determinants 16000:16000; automaton 512:512; gnomon output byte-identical three ways. NOT executed by the auditor, named on the seat: the 62:62 and 34:34 suites, the 311:311 regeneration, the Δ-512 vectors, the Merkle root, hardware, Zenodo custody | 0:1 on the executed subset | seal entry `chatgpt-symbit-independent-audit-2026-12-10`, chain head `520ec2d300e050c3d466986da1dfaa75bb5835e6c70e8e66281de4b5aeaa58ea`; bundle SHA-256 `9645869ffee4a400c2f7b143311173c032b4f5af3fe8b7fe2a1a0fd3fad3b322` | [A] | STANDS (at the fenced subset stated) |
| 27 | ChatGPT evidence package of 2026-12-10 (a second conversation: the Franklin and Luo Shu fixtures and the elemental harness of seats 13–14), benchmarked at the desk | desk benchmark by execution and primary sources; observer stub `proofs/seat_stubs.py` verifies the package's custody digest | claim census 34:1 seats — STANDS 30:1, DOES NOT STAND 2:1, NOT FOUND 2:1; settled 32:34, of which 22:34 executed at the desk | 0:1 on the executed seats | seal entry as seat 13; package SHA-256 `851150a256cfc8f5a87d1432b7a65d911c00a2d65b452d79c6c64247ce5cec05` | [A] | STANDS (at the census stated; the 2:1 failures ride the audit record) |
| 28 | Gemini's full-audit agreements: the second house's executions agreeing with the primary record | desk review of the hand-in against the primary record; observer stub `proofs/seat_stubs.py` verifies the review's custody digest | agreements 10:1 STANDS; discrepancies 5:1 stay in the audit record only, unmerged | 0:1 on the agreement seats | seal entry `gemini-first-world-full-audit-review-2026-12-09`, chain head `1f52cd716066eed179063e0c77abcdf9b0540591df5c713a5f95db4aeab4effa`; review SHA-256 `f58adee6ee112752d819ed590d65dbf90a3648b6d55b3e9c6798106c2a3f2c42` | [A] | STANDS (at the agreement seats) |
| 29 | IQM Garnet hardware runs: real quantum hardware executed the desk's circuits and returned counts, unmitigated | IQM Resonance, Garnet; observer stub `proofs/seat_stubs.py` verifies the run record's custody digest — execution on hardware is not re-runnable here | 2:1 jobs completed at 1000:1 shots each, 6:1 qubits (QB10, QB14, QB15, QB16, QB19, QB20): round trip's expected state is the distribution's mode at 111:1000 — STANDS at the mode; forward's expected state present at 86:1000 against a mode of 119:1000 — a clean mode confirmation DOES NOT STAND, booked at true size on this line | counts booked whole | seal entry `iqm-garnet-first-run-result-2026-11-27`, chain head `c71d8e7911c5c31ad5bae538fcd34b1848981ec4a0f9a03bb40a2d73d0a2f974`; jobs `01a21dec-1e89-76e4-b7c4-890a85818b1f` (forward), `01a21dec-e8a7-750d-973a-2cf8e7d738a6` (round trip) | [A] | STANDS (at the sizes stated on the line) |
| 30 | IBM alpha–omega run: the full-width adder batch (forward, exact inverse) on IBM Quantum | gate record and resume record; observer stub `proofs/seat_stubs.py` | 0:1 jobs fired — stopped at the access gate: authentication DOES NOT STAND through the registered connection (a registration-placement mismatch, measured; the key itself ungraded); no credit spent; the workload stands ready behind the gate | — unexecuted | seal entry `ibm-alpha-omega-run-2026-11-29`, chain head `3a6c812eabce9c3510796e5cd92ba27ec08f63df6db80452498bb0ab107db69b` | [D] | OPEN |
| 31 | The JOSS eligibility line (this ledger's own dated seat): the repository's public history against the journal's six-month gate | the journal's published gate, read at its source; the repository's root commit; observer `proofs/seat_open_seats.py` | first public 2026-11-12 (root commit `53fd5ede57`, 2026-11-12T14:55:51Z); six months complete 2027-05-12 on the desk's face, first day past the line 2027-05-13 on the audit's face — the two faces stated unmerged; a March 2027 turn-in is premature under the rule | — dated seat | ChatGPT-audit benchmark record, seal entry as seat 26 | [A] | PERFECTING (the submission stands past the line; the paper is a living ledger and this ledger is its evidence spine) |
| 32 | CI evidence in the repository: automated workflows that would run these seats on every push | the repository tree as it stands; observer `proofs/seat_open_seats.py` | NOT FOUND — the tree carries issue templates and no workflows directory; the observable system in `proofs/` is the desk-side seat until workflows are added | — unexecuted | ChatGPT-audit benchmark record, seal entry as seat 26 | [A] | OPEN |
| 33 | RFC 3161 live timestamp: a live .tsr against the solved notary's corrected endpoints | solved notary `symbit_rfc3161_notary.py`; observer `proofs/seat_open_seats.py` custody-verifies the solved file | offline seat STANDS (a 69:1-byte .tsq emitted and verified, SHA-256 `cd14c0c6df9d0a36fc6c42c3288503cd5d44cc5c799f448e03bd7b5335418dc2`); live dispatch NOT RUN — one attempt timed out at the response read and was not retried | — live seat unexecuted | seal entry as seat 16; solved notary SHA-256 `9381bdcbca9708d84d8b992cd1937b5750f5b00f47a4ddee46da9cd8cce15f2e` | [D] | OPEN |
| 34 | The Rhind engine revision: the second SHA-256 fold's rename (RHIND-SHA256-Feistel-40 form) and its U+133FA label (Z001 → Z015) | patch instructions, prepared; observer `proofs/seat_open_seats.py` | the engine file is NOT FOUND in desk custody — only its fold's domain string rides inside an external audit's verbatim custody; no revision can be struck against an absent file | — unexecuted | fix record, seal entry as seat 11 (`RHIND_PATCH_INSTRUCTIONS.md` rides the hand-off package) | [D] | OPEN |

| 35 | CORRECTION to seats 2 and 3 (the suite counts): the struck expectations stood at 46:46 and 29:29 (staging face); both suites were executed fresh — the wrapper suite grew 46:46 → 62:62 → **67:67** (the last step is this pass's 5:1 preflight regression tests), and the Finite Assistant suite executes **34:34** in this tree, meeting its release face; the runners now assert the executed counts and carry the history on their faces | fresh executions on this branch; runners `proofs/seat_native_suite.py`, `proofs/seat_finite_assistant.py` | wrapper 67:67 OK; Finite Assistant 34:34 OK | 0:1 | desk fix record, fix pass 2 of 2026-12-21 (fix-report-2) | [D] | STANDS |
| 36 | CORRECTION to seat 9 (the 311:311 / 316:1 faces, reconciled by execution): a clean regeneration of the four ledgers reaches 311:311 (306:1 native + 5:1 demo); running the demo a second time against the SAME demo ledger appends the same five event payloads again — 306:1 + 10:1 = 316:1 — indices and links advancing, chain verifying whole; the 316:1 face is a re-run on a saved ledger, not a second population | scratch-copy reproduction by two houses (Codex preflight; desk fix pass 2), never on the saved ledgers; runner `proofs/seat_native_ledgers.py` verifies the saved set | regeneration 311:311; second demo run 316:1 with payloads 6–10 identical to 1–5 | 0:1 | desk fix record, fix pass 2 of 2026-12-21; the historical 316:1 file itself stays NOT FOUND in custody, its cause now demonstrated | [D] | STANDS (at the reconciled size stated) |
| 37 | CORRECTION to seat 32 (CI): a workflow file now stands staged in this tree (`.github/workflows/proofs.yml`) and its steps were executed on a clean local checkout — both suites at their executed counts; the seat itself stays OPEN: no workflow has run on the public repository, and enabling Actions (the Workflows permission) is the author's act | the staged file; clean-checkout execution; observer `proofs/seat_open_seats.py` now reports the directory present | workflow steps executed locally: wrapper 67:67 OK, Finite Assistant 34:34 OK | — public seat unexecuted | desk fix record, fix pass 2 of 2026-12-21 | [D] | OPEN (staged; the public run is the author's act) |
| 38 | The Codex preflight's four code corrections, executed with regression tests: (1) Gate 1 capture — the handoff core canonicalized away the source spelling ("0.500" → (5, 1) → "0.5", literal return 8:9); the corrected core (`benchmark_handoff/deqgt_core_corrected.py`, beside the unmodified original) preserves spelling, raw pair, and scale before canonicalization — literal return 9:9, canonical pairs unchanged 9:9, all seven handoff suites still PASS byte-identical; (2) value equality vs pair identity scoped in `deqgt_symbit/exact.py` — the free pair returns d^2000:d^2000 after the thousand-cycle (value 3:3, pair identity 0:3), the fixed-scale seat returns the identical pair 3:3; (3) the symplectic form seat — `Symbit.verify` on the default path now scopes its invariant on its face (PASS — ROUND TRIP ONLY), and `census_verify` refuses any non-strict admission; (4) `Symbit.inverse` refuses unequal state lengths before subtraction (longer and shorter states both refused; the dropped-coordinate case (339, 226, 17) no longer returns (113, 226)) | the corrected core and its regression file `benchmark_handoff/test_deqgt_core_corrected.py`; the package suite `tests/test_wrapper.py` (5:1 new tests inside the 67:67 of seat 35) | before: 8:9 literal, unscoped PASS, silent coordinate loss — after: 9:9 literal, scoped verdicts, typed refusals | 0:1 | desk fix record, fix pass 2 of 2026-12-21 | [D] | STANDS |
| 39 | CORRECTION to seats 13–14 (custody seat): the elemental harness and its three data files are now packaged in this repository at `proofs/fixtures/elemental/` (byte-identical to the custody copies, digests asserted by the runner; PROVENANCE.md at the seat), and the runner reads them from that relative path — the seats execute from the repository alone and join the public core; the RDKit dependency and the formal-bookkeeping fence ride unchanged | packaged fixtures; runner `proofs/seat_elemental.py` | 118:118 PASS; 17:17 PASS, executed from the packaged seat | 0:1 | custody source: seal entry `chatgpt-evidence-benchmark-2026-12-10`, chain head `cf35151d8c3e1e3ed30a5dc98f028d05247a4a794bc571553176544f8f2d355e` | [D] | STANDS |

## Census of this ledger

34:1 lines — **STANDS 25:1 · PERFECTING 5:1 · OPEN 4:1.**

- STANDS: seats 1, 2, 4, 5, 6, 8, 9, 10, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29.
- PERFECTING: seats 3, 7, 11, 12, 31.
- OPEN: seats 30, 32, 33, 34 — each commissioned, each at full size, none dressed.

**Census restated 2026-12-21 (fix pass 2; the census above stands as
struck):** 39:1 lines — **STANDS 29:1 · PERFECTING 5:1 · OPEN 5:1.**

- STANDS: the 25:1 above, with seats 35, 36, 38, 39.
- PERFECTING: seats 3, 7, 11, 12, 31, unchanged.
- OPEN: seats 30, 32, 33, 34, with seat 37 (seat 32's staged
  correction, itself OPEN until the workflow runs publicly).

## How this ledger grows

Append-only. A new seat is a new line with the next number. A
correction is a new line naming the line it replaces and the executed
reason; the replaced line stands, struck by reference, never edited.
The two-layer seal is taken over this ledger at each state Hans
directs; the seal head of the state in which a line entered is part of
that line's provenance from the next state onward.

## Public modular evidence addendum — 2026-12-21

The historical values and custody referents for seats 6 and 7 above
remain unchanged. On a clean public checkout, seat 6 is optional and
not runnable while its original input is unshipped. Seat 7 grades
the bundled dimensions 8 and 16 separately (304 and 102 cases).
The following new seats use a distinct seeded public cohort and do
not certify the original 927-case fixture.

| Seat | Fresh public instrument | Result | Boundary |
|---|---|---|---|
| 40 | Dense determinant comparison | 309:309 | modular, Bareiss, rational elimination |
| 41 | Singular determinant comparison | 309:309 | duplicate-row prediction plus the three calculations |
| 42 | Swapped-row determinant comparison | 309:309 | signed diagonal-product prediction plus the three calculations |
| 43 | Wrong-result refusal | 927:927 | same cases as seats 40–42, deliberately wrong expected result |

Replay: `python3 framework_corrected/reviewer_modular_census.py`.


## Public CI reconciliation — 2026-12-21 Central / 2026-12-22 UTC

**Correction to seats 32 and 37: STANDS for the documented public run.**
The earlier OPEN record stays in custody above. The historical failed run
[50933096593](https://github.com/Munky213/deqgt-symbit-census/actions/runs/50933096593)
at commit `77a3e3aadc9ee7580693655dcc211992fea1ce50` reported two failed
seats, not one: seat 7 printed no total and seat 6 printed no census line.
Public core: PASS 13:1, FAIL 2:1, OPEN 1:1. Optional evidence:
NOT RUNNABLE HERE 18:1. The missing widened fixture explains the absent
historical totals (tree/runner derivation, not an exception quoted from the
log). No determinant mismatch was printed there.

The repair at `142353c140bb34704b8a0e782bb76510e121a169` separates the
original historical fixture, the bundled matrices, and the new seeded
cohort. The GitHub Actions run
[50935339440](https://github.com/Munky213/deqgt-symbit-census/actions/runs/50935339440)
at `3c31b98e5dd63f3e1ddf253f7e92a0f71ba11ac1` completed successfully.
Job 157237748500, step 7, prints SUITE VERDICT: PASS. The native wrapper
suite (step 5) ran 67:67; Finite Assistant (step 6) ran 34:34.
The observed proof census is:

| Class | Seats | PASS | FAIL | NOT RUNNABLE HERE | OPEN |
|---|---:|---:|---:|---:|---:|
| Public core | 19:1 | 18:1 | 0:1 | 0:1 | 1:1 |
| Optional evidence | 19:1 | 0:1 | 0:1 | 19:1 | 0:1 |
| Total | 38:1 | 18:1 | 0:1 | 19:1 | 1:1 |

Seat 7: 304:304 and 102:102, residual 0:1. Seats 40, 41, 42:
309:309 each, residual 0:1; seat 43: 927:927 wrong-result refusals
on those same matrices, residual 0:1. Seat 6 remains NOT RUNNABLE
HERE: the original 927:1-case widened fixture is outside the public
tree. Seat 34 remains OPEN. The 19 optional seats are not passes.
These counts are the GitHub log's per-seat observations, not a claim
of 38 independent new mathematical proofs. The local CI observer
checks for the workflow directory; the linked run is the evidence of
actual remote execution, not the directory check.

Muse's landed-branch audit independently matched the snapshot files
126:126. It explicitly lacked the later Actions logs; the evidence
above closes that observation without rewriting the prior audit or
relabeling the historical fixture. ChatGPT/Codex prepared the
reviewer additions; Hans Lee Simmons is the author. No merge, journal
submission, or decision on the optional ORCID field is implied.

## 2026-12-27 — supplemental integer recovery example

| # | Seat (claim) | Instrument | Executed count | Residual | Seal head / source | Class | Status |
|---|---|---|---|---|---|---|---|
| 35 | Recover the within-round calendar offset and test the archived eclipse timing differences | [runner](proofs/seat_eclipse_1351.py) and [source replay](proofs/eclipse_1351/README.md) | 18980:18980 offsets recovered, 637:637 within 3600 s, 3:4 essay dates agree | 0:1 regression discrepancies. Event 07979 nominal −90 s, catalog minus essay −3 days | [2026-12-27 replay](proofs/eclipse_1351/replay.txt), derived pairs SHA-256 `0c1e48ebe251f44d9d7b74384ddec4fe977cd26f5f352cd114c0feee125f8a78` | [D] | PERFECTING |

Updated census including this addition: 35:1 lines — STANDS 25:1 · PERFECTING 6:1 · OPEN 4:1.
The earlier census records seats 1–34. Entry 35 awaits external replication and print-source review. No new two-layer seal or symplectic census result is claimed.
