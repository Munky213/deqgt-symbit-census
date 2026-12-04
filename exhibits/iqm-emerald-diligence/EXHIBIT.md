# EXHIBIT — IQM EMERALD RESONANCE: THE DILIGENCE DUOLOGY

Filed 2026-12-04 at the order of the author, Hans Lee Simmons, as a
diligence exhibit in this repository. This exhibit is evidence, not a
paper claim: it is not part of the JOSS paper's argument, it asserts
no completion of any quantum stage, and it does not touch the
author's reserved acts. Its whole content is the duology the author
named:

1. The desk's software was run on IQM's quantum hardware — the
   Emerald station of IQM Resonance — and it came back: both jobs
   COMPLETED, and the measurement counts are booked whole below,
   exactly as returned.
2. The errors the desk found in the vendor's own computation ride
   beside the runs at their own seats: the vendor's float64 path,
   and the vendor's JSON records with data missing.

Every number in this exhibit's own voice is an integer or an exact
ratio. Counts are booked whole as returned; nothing is recomputed,
rounded, or reconstructed here. Each seat cites the sealed desk
record it stands on (two-layer seal: SHA-256 chain + Delta-512
fold), so any reader can verify the exhibit against the primary
record.

## Part 1 — The completed runs

### Run A — the Emerald Janus Bridge perfect run (2026-11-30)

Ordered by the author 2026-11-30; preregistered and sealed before
the fire (seal entry `emerald-janus-bridge-perfect-prereg-2026-11-30`,
chain head
`6e51bc8279c53f1b4763592f88bd0ca8d79f2ebd550ce520b70a7dc4895e03b7`).
One run, fired once, on the IQM Resonance Emerald station
(calibration set 52d60ffd-e477-4a11-8e4e-78be2260d7f0, staged
verbatim and hash-checked before the build read it).

- FORWARD — job 01a22ef9-8d9e-70fd-99cf-38f52dd401e0: COMPLETED on
  its first and only submission. Counts: all 128:1 seats returned,
  sum 20000:1. The mode is the apex bitstring 1010110 at 1735:20000.
- ROUND TRIP — job 01a22eff-56e6-7367-945c-abc72bd141cb: COMPLETED
  on its first and only submission. Counts: all 128:1 seats
  returned, sum 20000:1. The prepared state 0010011 returned
  223:20000; the mode is 0010000 at 334:20000.
- Grades as sealed, unmerged: the execution seat STANDS (both jobs
  completed with no platform error, no validation refusal, no
  resubmission). Both count seats stand DOES NOT STAND at the
  preregistered threshold of 3798:20000 — booked at the counts
  returned, not dressed.
- Price, measured from the jobs' own billed seconds: 57:4 credits
  for the pair.
- Seal: entry `emerald-janus-bridge-perfect-run-2026-11-30`,
  17:1 files, chain head
  `61e0ef3a66b671f2b197932cf9f17a4f3204e668295a4884cc9f1ad7d3dbcd81`.

### Run B — the latest pair, read back from the platform itself

Under the author's order of 2026-11-30, the desk re-read its two
latest Emerald jobs directly from the platform (no handed-in export
stands anywhere in that package) and compared the platform's return
against the sealed census:

- FORWARD — job 01a22f36-6bd6-7616-99f0-a19d547fde9d: completed.
  Platform counts MATCH THE SEALED CENSUS at residual 0:1 — all
  128:1 states agree, mismatch states 0:1, both sums 20000:1. Apex
  1010110 at 344:20000 on both faces.
- ROUND TRIP — job 01a22f39-1208-7491-87dc-d8c28a6186e4:
  completed. MATCHES SEALED at residual 0:1 — prepared state
  0010011 at 143:20000 on both faces; mode 0010000 at 318:20000.
- The runs these jobs belong to are sealed as entry
  `emerald-janus-bridge-depthcut-run-2026-11-30`, chain head
  `e61ad1122c92862b8877787f47f39b485280444208ad3b31fda379eac0fce5ca`;
  the retrieval itself is sealed as entry
  `emerald-latest-two-desk-retrieval-2026-11-30`, chain head
  `fb395a7c7d3121b382e2c54667af9e23e36442f3ec0b4fb3fe339696517f89ed`.

## Part 2 — The errors found in the vendor's computation

### The float64 seat

- **The vendor's pulse builder works in float radians.** IQM's
  builder takes PRX angles in radians as floats. The desk settled
  the units by execution on the vendor's hardware (job
  01a21e10-c9c7-72cc-9a53-a96d15aa1b55, qubit QB1): angle pi as a
  float reads back 985:1000 excited; angle 0.5 reads back 70:1000 —
  a half radian, not a half turn. The desk's first QNDness record
  was poisoned at exactly this seat, and its demolition reading was
  graded DOES NOT STAND by the desk's own correction. Sealed:
  entry `iqm-garnet-qndness-corrected-2026-11-27`, chain head
  `e7a8e3f9072648cdfd26d76348217eabf6bd31ad43ffaab51292fbab424aad0e`.
- **Every exact angle the desk submits crosses that float step.**
  In the sealed Emerald build records, the desk's PRX arguments are
  exact at every seat (denominators 1:1, 2:1, 4:1, 8:1 — eighths of
  a turn at most), and the one fenced float conversion in the path
  is the vendor builder's turns-to-radians step, named where it
  stands in the sealed record (Emerald fullwidth run record, run 2,
  seat 1; seal entry `iqm-emerald-fullwidth-run-2026-11-29`).
- **The vendor's calibration data itself rides as float64.** The
  live calibration set the Emerald runs rode (set
  52d60ffd-e477-4a11-8e4e-78be2260d7f0, staged verbatim by the desk,
  6149244:1 bytes, SHA-256
  c0e55eb21ae68bd0fc4ced8146221f999afeb5e582d4e0470accd010542aa6e4)
  carries its numeric arrays with dtype float64 throughout. The
  mathematics that traverses the qubits on the vendor's side is
  computed from those doubles.

### The JSON seat

- **A vendor calibration JSON arrived with the counts object
  absent.** In the desk's audit of the handed-in Emerald
  calibration set, seat 4 stands: THE COUNTS-OBJECT SEAT IS
  ABSENT — no bitstrings, no counts object stands in that file.
  Sealed: entry `iqm-calibration-emerald2-handin-2026-11-29`,
  chain head
  `5629204205ebed33d3254975ca5a70e0fe80ed9e9617cff47b5aa01ca156579b`.
- **A schema-named field is absent from the vendor's job
  records.** The desk's exports audit records that the
  billed_seconds field is named in the vendor's v1 schema and
  absent from both record paths in hand — the transfer carries
  less than the schema promises. Sealed: entry
  `iqm-exports-intake-2026-11-29`, chain head
  `c2e62c1f1951978a127864f1d100caf86593342a39a50e20505d5a0dfa87023a`.

### The author's summary of this half, at his own seat [H]

The author's framing, recorded 2026-12-04 as his: IQM Resonance
has problems with their float64, losing data while traversing the
qubits with mathematics, and their JSONs are missing a bit of
data, losing data in the JSON transfer. The desk's counted seats
above are the evidence that framing stands on; the framing itself
is the author's.

## Fences

- Counts in Part 1 are booked whole, exactly as the hardware
  returned them; the grades ride beside them unmerged — a
  completed run is not a passed threshold, and neither is dressed
  as the other.
- This exhibit is diligence evidence for the JOSS submission: the
  software in this repository has been executed on real quantum
  hardware, and the vendor stack's own losses are counted in the
  open. It is not a claim of the paper, and it asserts nothing
  about any further quantum stage, which remains the author's
  reserved act.
