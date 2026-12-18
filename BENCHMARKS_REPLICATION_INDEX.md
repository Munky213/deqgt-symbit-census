# Benchmarks and replication — index (DRAFT, staged 2026-12-18)

Staged by the desk in the fixes tree, answering the discovery item
of Codex's public GitHub handoff assignment (2026-12-18): one
index for the benchmark handoff, the proof ledger, the test
receipts, and the hardware exhibits. One run, one entry; repeated
reports of the same run link back to its entry and are never
counted twice. A historical output, a fresh execution, a digest
check, and a hardware run each carry their own evidence and date.

This file is a draft for the public README's "Benchmarks and
replication" link. It lands with the push at Hans's approval; the
desk pushes nothing. Base for every repository path: HEAD
f8adbfbdf3bd3809f31652ae4caaa92262575c84 of
Munky213/deqgt-symbit-census. Counts are exact ratios; no decimal
stands in this index. A field the record does not carry is printed
NOT IN RECORD, never filled by inference.

Custody classes: [A] primary or published record · [D] desk
derivation, executed · [H] Hans's construction or ruling.
Status: STANDS / PERFECTING / OPEN, as the proof ledger grades
them — this index reports the ledger; it does not re-grade it.

## Group 1 — The proof-ledger runs (34:1 seats)

Source: PROOF_LEDGER.md (the ledger is the evidence spine; its
full lines govern over this index's compressed entries).

| # | Run (code → input) | Environment | Observed : expected | Residual | Inverse | SHA-256 / seal head | Status |
|---|---|---|---|---|---|---|---|
| 1 | `gnomon/desk_execution.py`, runner `proofs/seat_gnomon.py` → the founding symplectic map | repository, Python 3 stdlib | output byte-identical to the sealed output | 0:1 | round trip run home at 0:1 in the same entry | seal `gnomon-symbit-bridge-2026-11-07`, head 4d06881d… | STANDS [D] |
| 2 | `proofs/seat_native_suite.py` → native macro-wrapper test suite | repository staging tree | 46:46 executed 2026-12-10 (declaration census at HEAD 62:1; fresh faces at Group 3) | 0:1 | — | repository `native_harness/` | STANDS [D] |
| 3 | `proofs/seat_finite_assistant.py` → Finite Assistant suite (VO2 loop + demon ledger) | repository staging tree / release record | 29:29 staging; 34:34 release record — both faces, neither merged | 0:1 (balance) | — | repository `finite_assistant/` | PERFECTING [D] |
| 4 | `proofs/seat_bareiss.py` → corrected Bareiss stress (`framework_corrected/fixed_bareiss_stress.py`) | repository | 908:908 pass, 0:1 fail | 0:1 | — | `framework_corrected/FIX_OUTPUT.txt` | STANDS [D] |
| 5 | `proofs/seat_bareiss.py` → historical as-printed Bareiss, preserved unrevised | repository | 829:908 pass; 79:908 fail, all 79:79 sign-only | the 79 failures are the seat | — | `framework_benchmark/BENCH_OUTPUT.txt` | STANDS as a preserved historical seat [A] |
| 6 | Widened Bareiss census (Rust i128, C++ __int128, Python int) → 128-bit and arbitrary-precision agreement | cross-language, desk 2026-11-26 | 927:927 (staged 64-bit runner 924:927, disqualified where it wraps) | 0:1 | — | fixture `symbit-platform-native-2026-11-13/fixture.json` | STANDS [D] |
| 7 | `proofs/seat_modular_lane.py` → modular lane (`framework_corrected/modular_bareiss.py` + test) | repository (files staged in this fixes tree) | 1333:1333 exact (927:927 census; 304:304 at n = 8:1; 102:102 at n = 16:1) | 0:1 | — | seal `oaert-open-seats-solve-2026-12-10`, head 22a50317…; fresh desk re-execution 2026-12-18: 1333:1333 (see Group 4) | PERFECTING [D] |
| 8 | `proofs/seat_ca.py` → reversible automaton, 3:1 step forms | repository | 512:512 states each form; fixed points 64:512, 64:512, 8:512 | 0:1 | bijective over the full state space, round trip exact | repository `framework_corrected/` | STANDS [D] |
| 9 | `proofs/seat_native_ledgers.py` → the append-only native ledgers | repository | 311:311 internal (5:1 + 102:1 + 102:1 + 102:1); public regeneration 306 + 10 — faces unmerged; the +10 face's five records beyond 311:1 NOT identified by ID in the shipped record (open commission) | 0:1 | ledgers regenerate byte-identical at the desk seat | `native_harness/results/independent-ledger-check.json` | STANDS at the fenced size stated [D] |
| 10 | `proofs/seat_delta512.py` → Δ-512 specification test vectors | repository | 4:4 vectors | 0:1, unfold 1:1 | fold/unfold exact | `DELTA512_SPEC.md`, `delta512_vectors.json` | STANDS [D] |
| 11 | Δ-512 fork closed by naming: benchmark fold renamed SHA256-Feistel-40 (new revision beside its original) | desk fix run 2026-12-10 | rename behaviour-neutral: Bench 6 chain head and Merkle root unchanged by the rename alone | 0:1 | both folds round-trip at 0:1 | seal `oaert-synthesis-fix-2026-12-10`, head 1c0e920e…; revised file SHA-256 5899ab1c… | PERFECTING [D] |
| 12 | Merkle domain separation (RFC 6962 form) in revised Bench 6 | desk fix run 2026-12-10 | forged-list collision reproduced in the original; killed in the revision — root([t1,t2,t3]) 92457829… ≠ root([t1,t2,t3,t3]) dae1c06c…; revised root e34fcd24… | 0:1 | — | seal as seat 11 | PERFECTING [D] |
| 13 | `proofs/seat_elemental.py` → elemental bookkeeping identities (electron-memory harness) | desk re-execution 2026-12-10 | 118:118 identities | 0:1 | each identity's inverse closes in the same run | seal `chatgpt-evidence-benchmark-2026-12-10`, head cf35151d… | STANDS, formal bookkeeping only [D] |
| 14 | `proofs/seat_elemental.py` → reaction stoichiometries | desk re-execution 2026-12-10 | 17:17 equations close on atoms and net charge | 0:1 | — | seal as seat 13 | STANDS, formal bookkeeping only [D] |
| 15 | `proofs/seat_cbor.py` → zero-drift CBOR manifest (`symbit_cbor_lossless_verifier.py`, hand-in dossier custody) | desk-audited by execution 2026-12-08 | 6:6 seats; payload 4742:1 bytes; round-trip byte mismatch 0:1; Δ-512 fold mismatch 0:1 | 0:1 | deterministic CBOR round trip byte-exact | seal `gemini-zero-drift-dossier-audit-2026-12-08`, head 9d03edd8…; manifest SHA-256 821865b5… — NOT RUNNABLE from the public checkout (verifier in off-repository custody); public recovery is Hans's publication act | STANDS [A] |
| 16 | `proofs/seat_lean.py` → Lean theorem 1 `boris_cayley_unitary_universal` | Lean 4.35.0, pure core | compiles clean, exit 0:1 | 0:1 | — | seal `lean-rfc3161-solved-2026-12-09`, head e54881ed…; file SHA-256 7f96abb6… | STANDS on axioms [propext] only [D] |
| 17 | Lean theorem 2 `rotor_3_to_8_zero_residual` | the same | compiles clean | 0:1 | — | seal as seat 16 | STANDS, no axioms [D] |
| 18 | Lean theorem 3 `rotor_355_to_113_zero_residual` | the same | compiles clean | 0:1 | — | seal as seat 16 | STANDS, no axioms [D] |
| 19 | Lean theorem 4 `janus_det_is_one` | the same | compiles clean | 0:1 | — | seal as seat 16 | STANDS, no axioms [D] |
| 20 | Lean theorem 5 `janus_roundtrip_universal` | the same | compiles clean, exit 0:1 | 0:1 | the theorem is the universal round trip | seal as seat 16 | STANDS on axioms [propext] only [D] |
| 21 | Lean theorem 6 `scaled_hilbert6_bareiss_det` | the same | compiles clean; determinant 2435091120:1 by kernel `rfl` | 0:1 | — | seal as seat 16 | STANDS, no axioms [D] |
| 22 | `proofs/seat_franklin.py` → Franklin's 8:1 square | desk execution | rows/columns 260:1; halves 130:1; 2:1-blocks 130:1 at 64:64; bent class 260:1 at 32:64 per orientation — straight diagonals 228:1 and 292:1 DO NOT STAND as magic | 0:1 on the closing seats | rotational inverse recovers the square (seat 24's form) | seal `benjamin-franklin-benchmark-2026-12-10`, head 59e7640b… | STANDS with the refusal on its face [A]/[D] |
| 23 | `proofs/seat_franklin.py` → Franklin's 16:1 square | desk execution | rows/columns 2056:1; halves 1028:1; 4:1-windows 2056:1 at 169:169; 2:1-blocks 514:1; bent class 2056:1 at 128:256 — straight diagonals 1928:1 and 2184:1 DO NOT STAND | 0:1 on the closing seats | — | seal as seat 22 | STANDS with the refusal on its face [A]/[D] |
| 24 | `proofs/seat_luo_shu.py` → Luo Shu 3:1 square | evidence-package harness | 9:9 cells recovered; invariants 8:8 | 0:1 | rotational inverse recovers the square whole | evidence package, seal as seat 13 | STANDS [A]/[D] |
| 25 | The anti-symplectic seat (negative proof, kept): Franklin's 180° rotation is bijective and unimodular yet anti-symplectic | exact integer execution | the full 64:64 form test: P^T Ω P = −Ω, det P = +1:1, P² = I | 0:1 | P is its own inverse | seal as seat 11 | STANDS [D] |
| 26 | ChatGPT's independent audit of SYMBIT v1.0.0, executed subset (a second house's run — no house certifies itself) | the auditor's hardware | bundle digest identical; Bareiss 908:908; independent determinants 16000:16000; automaton 512:512; gnomon byte-identical three ways. NOT executed by the auditor, named on the seat: the 62:62 and 34:34 suites, the 311:311 regeneration, the Δ-512 vectors, the Merkle root, hardware, Zenodo custody | 0:1 on the executed subset | — | seal `chatgpt-symbit-independent-audit-2026-12-10`, head 520ec2d3…; bundle SHA-256 9645869f… | STANDS at the fenced subset [A] |
| 27 | ChatGPT evidence package 2026-12-10, benchmarked at the desk | desk benchmark | claim census 34:1 — STANDS 30:1, DOES NOT STAND 2:1, NOT FOUND 2:1; settled 32:34, of which 22:34 executed at the desk | 0:1 on the executed seats | — | seal as seat 13; package SHA-256 851150a2… | STANDS at the census stated [A] |
| 28 | Gemini's full-audit agreements (second house) | desk review against the primary record | agreements 10:1 STANDS; discrepancies 5:1 stay in the audit record only, unmerged | 0:1 on the agreement seats | — | seal `gemini-first-world-full-audit-review-2026-12-09`, head 1f52cd71…; review SHA-256 f58adee6… | STANDS at the agreement seats [A] |
| 29 | IQM Garnet hardware runs (real quantum hardware; not re-runnable here) | IQM Resonance, Garnet; 6:1 qubits QB10, QB14, QB15, QB16, QB19, QB20 | 2:1 jobs at 1000:1 shots each: round trip's expected state is the distribution's mode at 111:1000 — STANDS at the mode; forward's expected state 86:1000 against a mode of 119:1000 — a clean mode confirmation DOES NOT STAND, booked at true size | counts booked whole | the round-trip job is the inverse seat | seal `iqm-garnet-first-run-result-2026-11-27`, head c71d8e79…; jobs 01a21dec-1e89-… (forward), 01a21dec-e8a7-… (round trip) | STANDS at the sizes stated [A] |
| 30 | IBM alpha–omega run (full-width adder batch) | IBM Quantum via the registered connection | 0:1 jobs fired — stopped at the access gate: authentication DOES NOT STAND through the registered connection; no credit spent; the workload stands ready behind the gate | — unexecuted | forward and exact inverse stand staged | seal `ibm-alpha-omega-run-2026-11-29`, head 3a6c812e… | OPEN |
| 31 | The JOSS eligibility line (this repository's own dated seat) | the journal's published gate; the repository's root commit | first public 2026-11-12 (root commit 53fd5ede57, 2026-11-12T14:55:51Z); six months complete 2027-05-12 on the desk's face, first day past the line 2027-05-13 on the audit's face — the two faces stated unmerged; a March 2027 turn-in is premature under the rule | — dated seat | — | ChatGPT-audit benchmark record, seal as seat 26 | PERFECTING [A] |
| 32 | CI evidence in the repository | the repository tree as it stands | NOT FOUND — issue templates only, no workflows directory; PR #1 carries the checker (tools/run_gate.py, tools/GATE.md) with the workflow text in its body; the landing waits on Hans's Workflows grant | — unexecuted | — | ChatGPT-audit benchmark record, seal as seat 26 | OPEN |
| 33 | RFC 3161 live timestamp (solved notary, corrected endpoints) | desk | offline seat STANDS: a 69:1-byte .tsq emitted and verified, SHA-256 cd14c0c6…; live dispatch NOT RUN — one attempt timed out at the response read and was not retried | — live seat unexecuted | — | seal as seat 16; notary SHA-256 9381bdcb… | OPEN |
| 34 | The Rhind engine revision (RHIND-SHA256-Feistel-40 rename; U+133FA label Z001 → Z015) | desk | the engine file is NOT FOUND in desk custody — only its fold's domain string rides inside an external audit's verbatim custody; no revision can be struck against an absent file | — unexecuted | — | fix record, seal as seat 11 | OPEN |

## Group 2 — The benchmark handoff suites (Codex's clean-checkout run)

Source: Codex's "SYMBIT public GitHub handoff," 2026-12-18 —
clean-checkout and data replays by Codex, a separate hand outside
the Four Students, executed on the pinned public checkout
f8adbfbdf3bd3809f31652ae4caaa92262575c84, Linux x86-64, CPython
3.12.16; stdout matched byte for byte to each suite's expected
file. Custody: seal `codex-symbit-public-handoff-custody-2026-12-18`,
head a498846b…. These are Codex's executions, credited to his
hand [A-executed]; the desk did not re-run them (verification
rationing). The suites' own code and input files ride in
`benchmark_handoff/DEQGT_BENCHMARK_HANDOFF.md` at the pinned
revision; run `python3 run_all.py` on the extracted blocks.

| Suite | Observed : expected | Residual | Inverse | SHA-256 / evidence |
|---|---|---|---|---|
| A | 23:23 declared checks | as printed per check | as printed per check | handoff document SHA-256 d17ee086… (pinned file table) |
| B | 15:15 | as printed | as printed | the same |
| C | 25:25 | as printed | as printed | the same |
| D | 8:8 | as printed | as printed | the same |
| E | 6:6 | as printed | as printed | the same |
| F | 5:5 | as printed | as printed | the same |
| **Suites A–F total** | **82:82** | — | — | — |
| G | independent residual check passed | 0:1 at its seat | — | the same |
| Macro-wrapper unit tests (fresh, clean checkout) | 62:62 | 0:1 | — | Codex's receipt; agrees with the HEAD declaration census (Group 1, seat 2's second face) |
| Finite Assistant unit tests (fresh, clean checkout) | 34:34 | 0:1 | — | Codex's receipt; agrees with the release-record face (Group 1, seat 3) |
| Public replay blockers in the same run | seats 6, 7 (modular lane), 13, 14 (elemental harness), 15 (CBOR) fail or return NOT RUNNABLE HERE from the public checkout — absent inputs beside exit code 0:1; CI must assert each verdict, not the exit code | — | — | Codex's receipt; desk audit `codex-symbit-handoff-audit-2026-12-18`, head dbe5c12a… |

## Group 3 — The deterministic CBOR transfer fixture (Codex, 2026-12-18)

One fresh fixture, executed by Codex under Node.js 24.24.0 with
the project's companion TypeScript codec (source Git blob
b32d2ae133dbc0cb9b80af91900cc6d8c7d16231), and cross-constructed
independently in CPython. The desk verified the bytes and the
hash by its own hand [D] and hand-decoded the recovered state:
n = 22:1, d = 6:1 — the literal pair 22:6 riding unnormalized on
the wire — scale = 18:1, residual [0:1, 18:1], width
[9007199254740993:1, tag 2 bignum 18446744073709551616:1, tag 3
bignum −18446744073709551617:1]. Reordered keys encode to the same
bytes; substituting 11:3 changes the bytes; the decoder rejected
5:5 malformed inputs in Codex's run.

- Bytes (64:1): `a5616406616e16657363616c6512657769647468831b0020000000000001c249010000000000000000c34901000000000000000068726573696475616c820012`
- SHA-256: `40c6681d7d672cac38efc1f6f9bfdbbf5ab1ca79dfc0ed140804e2f0f5344f4e`
- Residual: 0:1 · Inverse: decode and deterministic re-encode return the identical bytes.

## Group 4 — Fresh desk execution for this staging (2026-12-18)

The staged modular-lane set, run whole from a scratch copy of
this tree's files plus its recovered dependency:

- Code: `framework_corrected/modular_bareiss.py` (SHA-256
  0522073a…), `framework_corrected/test_modular_bareiss.py`
  (0947e039…), `framework_corrected/fixed_python_reference.py`
  (46229272…, recovered 2026-12-18 from three byte-identical
  custody copies).
- Input: the fixture census inside the test script (927:1 census
  cases; 304:1 at n = 8:1, bound 255:1; 102:1 at n = 16:1).
- Environment: desk, CPython (the test runs as a script; under
  unittest discovery it reports 0 tests — the CI wiring must
  invoke it as a script).
- Observed : expected: **1333:1333 exact, residual 0:1** — agrees
  with proof-ledger seat 7 at every sub-count.
- Inverse: the lane's Garner CRT reconstruction is checked against
  the monolithic bigint determinant on every case in the run.

## Group 5 — The electron-transfer absorption (2026-12-18)

Source: Hans's hand-in of 2026-12-18 14:07 CST — the
evidence-gap closure MD (Polymath_student and the reviewers
named on its face), Codex's electron-transfer benchmark MD, and
its runner — absorbed at Hans's order "Full absorption and
update to GitHub etc symbit," which is the approval for this
group's files and for the index itself. Custody: seal
`electron-transfer-handin-custody-files-2026-12-18`, head
ccee68bd…; audit record `benchmarks/electron-transfer/
ABSORPTION_AUDIT_2026-12-18.md` in this push. Census of the
hand-in: **33:1 seats — AGREES 25:1 · NEW 4:1 · DISAGREES 0:1 ·
NOT FOUND 4:1.** These are new runs and new source
identifications; no entry above is edited or re-struck.

| Run (code → input) | Environment | Observed : expected | Residual | Inverse | SHA-256 / evidence | Status |
|---|---|---|---|---|---|---|
| `benchmarks/electron-transfer/DEQGT_Electron_Transfer_Audit.py` (Codex's runner, SHA-256 c59ab679…) → the published silicon record (Nishiguchi et al., Zenodo 10.5281/zenodo.7431564, file Fig1d.txt, SHA-256 c1476979…) | desk, CPython 3.12.3, sandbox copy; container rebuilt at the desk from the published inputs at the runner's pinned digests (the original audit archive is NOT FOUND in desk custody — its stated hash 8811cee3… rides [A]) | 20000:20000 fields; 207514:207514 bytes; time grid 10000:10000 at 64:100000 s; detector band return 3:3 widths | 0:1 on the digital seats | byte-exact recovery of the source file | desk run output sealed with the absorption audit | STANDS at the digital seats [D]; physical closure UNVERIFIED on the runner's own printed fence |
| the same runner → the published Freise calibration (Zenodo 10.5281/zenodo.3693569, file Fig3_EnergyScale.txt, SHA-256 a604d5f9…) | the same run | 10:10 fields; 272:272 bytes; adjacent gate-to-energy comparisons 4:4 | 0:1 | byte-exact | the same | STANDS [D] |
| Evidence-gap closure source identification → the CEAS Seahorse workbook (Peapen et al., pinned commit f638894b…) | desk parse of the workbook as published | rate tokens 3456:3456; elapsed-time tokens 1152:1152; background rows 48:1 at A01, A12, H01, H12; Raw sheet populated sensor rows 0:1 | 0:1 | the 1104:1104 conditional inverses ride [A-executed] at the hand-in's hand | workbook SHA-256 c584b08b… at the desk (no Codex receipt for it in desk custody) | STANDS at the source-and-count seats [D] |
| Evidence-gap closure source identification → the eChem ferrocene file (CRAN eChem 1.0.0, inst/extdata/ferrocene_data.csv) | desk execution on the package file | tokens 3200:3200; different current at 799:799 shared voltages; at 2:5 V the reverse-minus-forward difference 589729:20000000000 A exactly | 0:1 | token recovery whole | the package file at its CRAN face | STANDS at the count seats [D]; charge closure UNVERIFIED — the file carries potential and current columns only |
| Evidence-gap closure source identification → the U1537 rock-core Step 1 file (Zenodo 10.5281/zenodo.14564186) | desk hash and parse | file SHA-256 5d592095… (the transcript face's digest); field and moment tokens 2404:2404; time tokens 1202:1202; moment signs at rows 300–301 and 901–902 as stated; shared exact field lexemes across the split sweeps 0:1 | 0:1 | — | the published file at its Zenodo face | STANDS [D]; the separate 1000-token case's source NOT FOUND (audit seat F4) |
| Evidence-gap closure → station AU.PSAC3 and its new named window (2024-01-05) | EarthScope metadata aggregator and FDSN archive, read at their own faces | station FOUND (Geotech KS-2000; BHZ 40:1 per second); one record at the named window: start offset 195:10000 s, 200:1 samples, span 199:40 s | 0:1 at the header seats | the 200:200 count reconstruction rides [A-executed] | the archive's own response | STANDS at the station and header seats [D]; fills the station half of the PSAC3 commission |

Open beside this group, unmerged with it: the cellular
commissions K1 (donor-to-acceptor route), K2 (cellular charge
balance), K3 (ferrocene charge closure), K4 (the heat crossing)
stand UNVERIFIED at full size in the absorption audit; the
original audit archive, the workbook's Codex receipt, the
raw-Seahorse lexeme counts at a desk rule, and the 1000-token
rock-core source stand NOT FOUND (audit seats F1–F4).

## How this index grows

Append-only, with the ledger. A new run is a new entry with its
date, its hand, and its evidence; a repeated report of a run
already entered links back to that entry. Corrections stand as
new entries naming what they replace; no entry is edited or
erased. Links are checked from a signed-out view before the index
is called landed.
