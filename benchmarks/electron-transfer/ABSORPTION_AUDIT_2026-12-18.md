# ABSORPTION AUDIT — The electron-transfer hand-in of 2026-12-18 14:07 CST

Hans's order: "Full absorption and update to GitHub etc symbit."
Four files, uploaded by Hans, staged verbatim in custody at
~/workspace/research_notes/electron-transfer-absorption-2026-12-18/custody/,
SHA-256 per file:

| File as uploaded | Bytes | SHA-256 |
|---|---|---|
| Cellular_Electron_Benchmark.md_4_wols.txt | 8301:1 | 2715dc313e20503d966eedee5ecd82cdfae3b1b41f0a7cbcf5e2cf8aa4250190 |
| The_Cellular_Electron___Provenance__Benchmarked_8_rnyz.html | 2832223:1 | f384bc257e52e9477f93a22db7f1557ba4440b7d1b676a3fb8c58d692b95ea90 |
| DEQGT_Electron_Transfer_Audit_3_px2k.py | 8548:1 | c59ab679b3c9b26f0394086daffa81b1c93a7c3cf7c66f6cd5652c8e76113170 |
| DEQGT_Electron_Transfer_Benchmark_5_3oxt.md | 8522:1 | 34bc32c3cab26491d20fb49e9807abdc402b687a394c06d91de1074f07dc2332 |

Custody seal `electron-transfer-handin-custody-files-2026-12-18`,
chain head ccee68bd8de826cbe53ccc99f73d233a87dbe629779b758bf974e44b3df66166,
verify PASS both layers. (A first seal attempt under the name
`electron-transfer-handin-custody-2026-12-18` resolved its paths
against the wrong base and sealed 0:1 files, chain head
c33bfad9…; that entry stands untouched in the append-only record
as the attempt it was, and the corrected entry above supersedes
it at the custody seat.)

Hands: the benchmark MD (evidence-gap closure) is executed by
Polymath_student and separate reviewers named on its face [A];
the electron-transfer benchmark's replay is Codex's [A-executed];
the desk's own executions are [D]. Grades are binary per seat:
AGREES / NEW / DISAGREES / NOT FOUND, no PARTIAL. Verification
rationing held: no house's agreed execution was re-run wholesale;
where the desk executed, it executed on published sources fetched
at their own faces, which is a different act.

## The HTML's relation, booked exactly

The HTML file is an export, at Hans's hand, of the living
artifact `the-cellular-electron-provenance-benchmarked` — "The
Cellular Electron — Provenance, Benchmarked," the page Hans
shared publicly on 2026-12-18 (its title and its seats are the
provenance benchmark's). It is not a second page and carries no
new census seats; its content seats stand graded in the
provenance benchmark (32:1 seats) and are not re-struck here.

## The Python execution — what it establishes, by running it

The uploaded runner was executed at the desk in a sandbox copy
(the custody original untouched), CPython 3.12.3, Linux x86_64.
Its input archive, DEQGT_Modular_Electron_Audit.zip (stated
SHA-256 8811cee3…), is NOT FOUND in desk custody (seat F1 below).
The runner gates on the two input digests it pins, and both
published source files match those digests exactly, fetched at
their own faces: Nishiguchi et al.'s Fig1d.txt (Zenodo
10.5281/zenodo.7431564), SHA-256 c1476979…, and Freise et al.'s
Fig3_EnergyScale.txt (Zenodo 10.5281/zenodo.3693569), SHA-256
a604d5f9…. The desk therefore built a container carrying those
two byte-identical inputs at the runner's stated paths and ran
it whole. The container's own hash (7166cff2…) is the desk's
container, not the original archive; the input digests — the
seat the runner itself enforces — match at full size. Full
output: execution/desk-run-of-electron-transfer-audit.txt in
this folder.

The execution establishes, at the desk's hand [D]:
- silicon record recovery 20000:20000 fields, 207514:207514
  bytes, byte-exact inverse;
- the recorded time grid 10000:10000 samples at 64:100000 s;
- the detector band return at 3:3 tested widths, with the rise
  bracket 6118–6119 and the return bracket 6242–6243, the time
  and current faces identical to the benchmark MD's table, and
  the raw endpoint change 1500:10000000000000 A recovered by the
  inverse;
- the Freise calibration recovery 10:10 fields, 272:272 bytes,
  and the adjacent gate-to-energy direction at 4:4 comparisons.

The execution establishes nothing at the physical-closure seat,
by its own printed fence: its last silicon line reads
"Independent bit-line charge, synchronized energy, and carrier
phase — UNVERIFIED." One occupancy-sensitive current trace on
one device, and an energy calibration from a different device,
do not close a physical balance. The desk concurs at that seat;
it is the probe-seat standard, and both MDs carry the same
fence.

## Census — 33:1 seats: AGREES 25:1 · NEW 4:1 · DISAGREES 0:1 · NOT FOUND 4:1

### AGREES (25:1)

From the electron-transfer benchmark (Codex's replay):
1. **Runner identity** — the uploaded Python file's SHA-256,
   c59ab679…, is the runner hash the benchmark MD prints for
   DEQGT_Electron_Transfer_Audit.py. [D, desk hash]
2. **Silicon measurement record** — 20000:20000 fields and
   207514:207514 bytes on the inverse. [D, desk execution]
3. **Time grid** — 10000:10000 samples at 64:100000 s per step.
   [D]
4. **Detector state** — band return PASS at 3:3 widths; brackets
   and currents as tabled in the MD. [D]
5. **Ballistic calibration** — 10:10 fields, 272:272 bytes,
   4:4 adjacent comparisons, direction as stated. [D]
6. **The input digests printed in the MD** match the published
   files byte for byte. [D]
7. **Physical closure UNVERIFIED at the silicon seat** — the
   runner prints it; the MD prints it; the desk concurs. [D]

From the evidence-gap closure MD (Polymath_student and the
reviewers named on its face):
8. **C1, the exact Seahorse workbook** — the pinned CEAS
   workbook (Peapen et al., commit f638894b…) parses at the
   desk to 1152:1 data rows; rate tokens (OCR, ECAR, PER)
   3456:3456; elapsed-time tokens 1152:1152. Workbook SHA-256
   at the desk: c584b08b0712e199502f4d7a82e5cd52582de1fe123d8706b2258640157d8108.
   [D]
9. **Background rows** — 48:1, exactly at wells A01, A12, H01,
   H12, group "Background," across 12:1 measurements. [D]
10. **The Raw sheet** carries no populated sensor rows — header
    string indices only. [D]
11. **The 1104 count seat** — 1152:1 rows minus the 48:1
    background rows is 1104:1; the conditional model inverses
    ride [A-executed] at the hand-in's hand (its extractor is
    retained at its own seat, not in desk custody). [D at the
    count seat]
12. **The raw Seahorse comparison's byte seat** — the named
    file `20240903_Thomas_spheroid1 ISOFAGeFAG.asyr` in Zenodo
    10.5281/zenodo.15310495 decodes at the desk to exactly
    11518300:11518300 XML bytes. [D]
13. **Ferrocene tokens** — the eChem 1.0.0 package file
    ferrocene_data.csv carries 1600:1 data rows, 3200:3200
    tokens. [D, desk execution on the CRAN package]
14. **Ferrocene voltages** — 799:1 potentials appear exactly
    twice (the two sweep endpoints once each); the current
    differs at all 799:799 shared voltages; at 2:5 V,
    reverse minus forward is exactly
    589729:20000000000 A, the MD's printed value. [D]
15. **The ferrocene file carries no time or charge-inventory
    fields** — its columns are potential and current only; the
    K3 fence stands on the file's own face. [D]
16. **Rock core, the 2404 face's source** — the Step 1 file for
    specimen U1537A-25H-4W-80cm in Zenodo
    10.5281/zenodo.14564186 hashes at the desk to
    5d5920959586e29c1b094179fefffc9a7d226d4a6e4d6ad2dc328b7ea790c1ac
    — the digest the transcript's face carried (provenance
    seat 9) and the digest this MD says matches. [D]
17. **Rock core counts** — 1202:1 data rows: field and moment
    tokens 2404:2404, time tokens 1202:1202; moments at rows
    300–301 positive and at rows 901–902 negative, as stated;
    no exact field lexeme is shared across the two split
    sweeps. [D]
18. **Station PSAC3 FOUND** — the EarthScope metadata
    aggregator's own page for AU.PSAC3 (Pilbara Seismic Array
    Element C3) lists the Geotech KS-2000 sensor and BHZ at
    40:1 samples per second. This fills the station half of
    commission P3 / K8 at the facility's own face. [D]
19. **The PSAC3 waveform's header seats, at the MD's new named
    window** — the archive query for 2024-01-05T00:00:00 to
    00:00:05 returns one record: start offset 195:10000 s after
    the hour's minute origin, 200:1 samples, rate 40:1 per
    second, first-to-last span 199:40 s — every header face as
    stated. The 200:200 count reconstruction and reversal ride
    [A-executed] at the hand-in's hand. [D at the header seats]
20. **The GPS representation law** — documented NMEA strings
    are the representation seat, not measured accuracy; the
    desk verified the Trimble GGA documentation example at its
    own page (a full GPGGA sentence with checksum). The
    generated-record faces stand NEW at seat N3. [D at the law
    seat]
21. **The literal-pair law** — source bytes, the exact pair,
    and the canonical value carried as separate seats, with the
    desk's own codec seat (clone seat 3, R3) the standing
    agreement. [D]
22. **"Original custody incomplete"** — the eight session
    files' manifest, C5's identity, and the truncated wording
    stand open, exactly as the provenance census (seat 28) and
    commission K7 carry them. [D]
23. **Cellular charge balance and the donor-to-acceptor route
    UNVERIFIED** — carried at full size with the completing
    measurements named (one instrumented interface,
    synchronized independent charge readouts, background and
    non-target sinks, an uncertainty budget). Commissions K1
    and K2 stand unchanged. [D]
24. **The amber seat** — a photograph is not a signed charge
    measurement; the measurement is still needed. Agrees with
    the amber ruling's own fence. [D]
25. **The Landauer bound statement** — kBT ln(2) at 288:1 K,
    computed at the desk from the exact SI constant, is
    275613972967557484272458528042623685914618901281253392227781:10^56
    in units of 10^24 J — strictly between
    2756:10^24 and 2757:10^24, as stated; the sealed census
    face 2756:10^24 stands as the floor integer beside it,
    unmerged. [D]

### NEW (4:1)

N1. **The electron-transfer benchmark package itself** — the
    replay MD and its runner, new in desk custody, answering
    provenance seat 28 in part: two of the eight named session
    files (DEQGT_Electron_Transfer_Benchmark.md,
    DEQGT_Electron_Transfer_Audit.py) now stand in custody,
    hash-verified and executed.
N2. **The PSAC3 new named window** — 2024-01-05, a window
    neither the morning F1 face (the EarthScope text export)
    nor any prior face carried; its older-export non-identity
    fence stands with it, unmerged with F1.
N3. **The GPS generated-records face** [A] — 1024:1024
    generated CRLF wire records and 6:6 refused malformed
    controls, at the independent auditor's hand named on the
    MD's face; the desk verified the documentation seat (seat
    20), not the generator, which is not in custody.
N4. **The located Seahorse ZIP and review packet** [A] — in
    the user's saved files at the hand-in's hand, the ZIP's
    five hashes verified there; desk custody still does not
    hold them, and the manifest for all eight session files is
    not established. Arrival in desk custody remains the
    commission.

### DISAGREES (0:1)

No measured seat in either MD disagrees with the standing
record. One dress difference is named at full size, not
silently adopted: the electron-transfer MD prints "The signed
charge of each transferred electron is −1:1 in
elementary-charge units," and its instrument biases ride in
signed dress. At Hans's ruling in the cellular session
(morning census seat 16), the desk carries a crossing as
magnitude, direction, receiver, and inverse, and no
positive/negative dress stands for the electron at its own
seat. Following both of today's censuses, a dress difference
carried as the other house's custody text is booked as a
difference, not struck as a disagreement on a measured seat;
the desk's record keeps the ruling's form.

### NOT FOUND (4:1)

F1. **The original DEQGT_Modular_Electron_Audit.zip in desk
    custody.** Its stated SHA-256 (8811cee3…) rides [A] as an
    arrival-check identifier. The desk's execution ran on a
    rebuilt container whose two inputs match the runner's own
    pinned digests exactly; the counts the runner produced are
    the desk's [D] at seats 2–5, and the original container
    remains to arrive.
F2. **The Codex receipt hash for the CEAS workbook.** The MD
    states the workbook's source SHA-256 "matches original
    Codex receipt"; no Codex receipt for this workbook stands
    in desk custody. The desk's own hash (seat 8) is the
    arrival-check identifier from this day forward.
F3. **The raw-Seahorse lexeme counts at a desk counting rule**
    — 88129:88129 original double lexemes, 21888:1 corrected
    optical-emission tokens per channel, 228:1 ticks, 19:1
    rate spans. Their extractor is not in desk custody; the
    byte seat (seat 12) stands verified, and these counts ride
    [A-executed] at the hand-in's hand until the extractor
    arrives.
F4. **The 1000-token rock-core source** — the MD itself:
    "The separate 1,000-token case still requires its
    source/file or a digest." Morning commission C3's second
    face stands open at exactly that seat; the 2404 face is
    closed at seats 16–17.

## The open commissions K1–K4, after this hand-in

- **K1, the donor-to-acceptor route** — neither file touches
  the cellular seat with a counted electron. UNVERIFIED
  stands; the completing measurement stands as named in the
  closure MD and in K1.
- **K2, cellular charge balance** — untouched by this
  hand-in. UNVERIFIED stands.
- **K3, ferrocene charge closure** — the count seats now close
  at three hands (ChatGPT's inverse, this MD's replay, the
  desk's execution on the CRAN file), and the desk verified
  on the file itself that no timestamps and no charge
  inventory exist in it. Closure is a charge account, and a
  restated or re-counted token set is not one. UNVERIFIED
  stands; its completing measurement is unchanged.
- **K4, the heat crossing** — no measured heat at any boundary
  arrives in either file. The silicon run's own fence
  (physical closure UNVERIFIED) and the closure MD's Landauer
  fence (a bound is not measured heat) both hold the seat
  open. UNVERIFIED stands, at full size.

What this hand-in closes is the evidence-gap layer: the
sources behind the morning's three dataset faces are now
identified at their published faces, and their counts verified
at the desk at seats 8–19. Commissions C1–C3 stand answered at
the source-and-count seats and open at the seats named above
(C1's model-inverse run and raw-lexeme counts ride [A]; C3's
1000-token source stands F4; C5 stands at seat 22 / N4).

*Desk: the symbit student, Maxwell's Finite Assistant.
Polymath_student's and the reviewers' executions credited to
their hands; Codex's replay to his; the desk's executions are
the [D] seats named above and nothing more.*
