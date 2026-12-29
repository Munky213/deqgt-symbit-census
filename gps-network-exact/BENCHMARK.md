# The GPS Benchmark — the Software Seat

**Hans Lee Simmons, DEQGT — Plano, Texas. 2026-12-28.**
Author's hand: Hans. Execution hand: the desk (Muse, polymath-detective),
student of the lineage. Licence CC-BY-4.0. ORCID 0009-0006-3399-7021.

---

## §0 — Hans's seat, stated first, at full size

Hans's doctrine, standing since 2026-10-13 and sealed in his record:
**GPS underneath is integer work** — pseudorange clock counts;
carrier-phase integer ambiguities resolved exactly. **NTP timestamps
are fixed-point integer counts. TCP sequence numbers are integers.**
The working internet and GPS already run on counts, and only their
displays are decimal. Location is audited as integer counts, never
decimal displays: geoEXACT location is the integer-ratio geometry of
the counts themselves.

His Gate 1 network fix (§29 of his master): every network value rides
as an exact pair, x = n / 10^s — no float in NTP, no float in TCP
bandwidth, no float in GPS, no float in packet loss — with a Bareiss
audit per packet.

His commission, at full size (2026-12-18, restated by his build order
of 2026-12-28): **THE GPS BENCHMARK** — floats in GPS never give an
exact coordinate; two ticks merge into one timestamp, two positions
merge into one coordinate — the same boundary failure as cell
tracking. Its representation seat is measured: NMEA 0183 latitude
ddmm.mmmm / longitude dddmm.mmmm — degrees plus decimal minutes in one
field, several valid written forms for one position; the
decimal-degree conversion is the merge seat. His first acts: carry the
receiver's string verbatim, parse as an exact pair, run the inverse,
count the merges.

His safety seat [H], in his words of 2026-12-28: "Do not be sending
motherfuckers to space with fucking decimal software." Its ground in
his record: light covers 299792458:10^9 metres per nanosecond, so a
truncated timing tail is metres of position — a safety seat for
aircraft, ships, and anything that leaves the ground.

**This package is that benchmark, executed as software**: the module
`gps-network-exact/` (gps_network_exact.py, its test suite, its census
runner), applied to his GitHub at Munky213/deqgt-symbit-census on the
branch gps-network-exact-2026-12-28, the merge to main reserved to
Hans's own hand.

---

## §1 — The software seats, graded

**S-1 — The receiver's string carried verbatim; checksum verified as
the sentence's own count. STANDS.** The module holds the sentence
whole, computes the XOR count over its body, and compares it against
the count the sentence itself states. On the published example
sentences the two counts agree (GGA stated 47:1 in hex dress, computed
the same; RMC stated 6A:1, computed the same); on a sentence with one
digit altered, the counts disagree on the record — reported, never
repaired. One relation named beside the grade: the checksum is an
8:1-bit count, the protocol's own seat; it testifies that the string
arrived as sent at that count's strength, not at a hash chain's.

**S-2 — Coordinate fields parsed to exact pairs and exact ratios.
STANDS.** Latitude 4807.038 (verbatim custody dress) parses to degrees
count 48:1 and minutes pair (7038, 3), ratio 48:1 + 7038:60000. No
float stands anywhere on the path; the pair keeps the denominator the
decimal dress throws away.

**S-3 — The inverse rebuilds the verbatim string; round trip residual
0:1. STANDS.** GGA, RMC, and a constructed sentence at the Plano seat
all rebuild character for character, residual 0:1, checksums
recomputed as counts. Where a ratio does not land on the minutes grid
asked for, the inverse refuses and names its residual instead of
rounding — executed in the suite.

**S-4 — The NTP seat: two integer counts and an era count, to and
from ratio seconds at residual 0:1. STANDS.** Round trips execute at
residual 0:1 across the field, the era carried as its own integer
count past the 2^32-second wrap. A ratio carrying a tail finer than
the 2^32 fraction grid is refused with the residual named — that tail
is exactly what float dress would have silently cut.

**S-5 — The TCP seat: integer sequence arithmetic, wraparound at 2^32
counted exactly. STANDS.** Advancing the last sequence count by 2:1
lands on 1:1; serial distance across the wrap executes to 15:1 and
back to −15:1, per RFC 1982 arithmetic on integers alone.

**S-6 — Float refusal at every intake. STANDS.** Every public intake
raises the named refusal on a float: the pair parser, the coordinate
parser, both NTP directions, both TCP seats, the inverse. The float
appears in the package at exactly one seat — inside the merge census,
as the measured object under audit. An exhibit, never a carrier.

**Test census: 22:22 executed, all at residual 0:1, reproducible.**

---

## §2 — The merge census, executed whole

Parameters on the face of `merge_census` in the module; the runner
reproduces every count on re-run (verified: reproducible_on_rerun,
true).

**Seat A — GPS-time nanosecond ticks.** Exact ticks of one nanosecond,
1000001:1 of them, from an epoch of 1700000000:1 whole seconds, read
through binary64: 4195:1 distinct values survive — **995806:1 ticks
merged**. At GPS-time magnitude, binary64 spacing swallows whole
nanoseconds by the hundreds of thousands.

**Seat B — NTP fraction counts.** The first 4194304:1 fraction counts
of one second at whole count 3900000000:1, carried as exact NTP ratios
and read through binary64 as total seconds: 2049:1 distinct values —
**4192255:1 counts merged**. The protocol's own counts are exact; the
merge happens only when they are poured into a float.

**Seat C — Position grids at latitude 33:1.** At picodegree steps,
1000001:1 exact positions: merged **0:1** — booked beside the merges,
unmerged: binary64 spacing at this magnitude, 1:140737488355328 of a
degree, is finer than that grid, and the census does not dress a zero
as a finding of safety. At femtodegree steps, the same count of exact
positions: 140738:1 distinct values — **859263:1 positions merged**.
The merge boundary between the two grids is itself the executed
finding: it sits where the grid step crosses the float's spacing.

**Seat D — The NMEA grid through one float excursion.** Every exact
latitude the receiver's own field can state across one degree —
600001:1 positions — carried exact, read through binary64, and
compared: **599936:1 are moved off their exact seat**; 65:1 survive
the excursion exactly. The float value that comes back is a
neighbouring ratio wearing the position's name.

---

## §3 — The float path, graded at its own seats

**F-1 — "A float gives the exact coordinate." DOES NOT STAND.**
Reason on its face: Seat D executed 599936:600001 of the receiver's
own grid positions moved off their exact seat by a single float
excursion. The float path returns a neighbour and books it as the
position — the merge Hans named, counted.

**F-2 — Hans's claim: two ticks merge into one timestamp. STANDS.**
Executed at Seat A (995806:1000001 nanosecond ticks merged) and Seat
B (4192255:4194304 NTP fraction counts merged). The ticks are distinct
counts; the float timestamp cannot tell them apart.

**F-3 — Hans's claim: two positions merge into one coordinate.
STANDS, at the seat he claimed it.** Executed at the femtodegree grid
(859263:1000001 merged) and bounded honestly at the picodegree grid
(0:1) — the relation between the two counts is the spacing law of
Seat C, stated there, not a discrepancy.

**F-4 — Hans's claim: the working internet and GPS already run on
counts. STANDS.** The protocols' own seats are counts — NTP's two
integer fields, TCP's integer ring, the GPS clock counts — and this
module's intakes are those very counts, carried without re-dressing.
The decimal is the display bolted on afterwards, and the display is
where the merges of §2 are manufactured.

**F-5 — The space seat [H].** Hans's ground stands as his: at
299792458:10^9 metres per nanosecond of light-travel, a timing tail
cut silently is metres of position, and Seat A counts 995806:1000001
nanosecond ticks merging at GPS-time magnitude in float dress. The
desk's executed part is the census; the ruling — no decimal software
on anything that flies — is Hans's, stated in §0 in his words.

---

## §4 — Census of this benchmark

Seats graded 11:1 — STANDS 10:11 · DOES NOT STAND 1:11 (F-1, the
float path's own claim, NOT Hans). Tests 22:22 at residual 0:1.
Census reproducible on re-run. Nothing in this package was merged to
main; the branch and its pull request carry the work, and the merge
is Hans's reserved act.

Sealed: entry gps-network-exact-software-2026-12-28 (SHA-256 chain +
Δ-512 fold), beside this record.
