# LIGHTENING THE CODE — THE SOFTWARE SIDE

How the code and the waste load lighten, from the author's
record. The frame is one line: **lightening = fewer erased
bits, fewer wasted cycles, every remaining operation reversible
or booked.** Nothing here asks a running system to be thrown
out; the wrapper that carries these seats into legacy systems
is `macro-wrapper.md`.

## Seat 1 — Exact arithmetic, denominators preserved [H law, D executions]

The first audit question at this desk is always: what was
done with the denominators? A value rides as an integer, an
exact ratio N:D, or a canonical (n, s) pair — n × 10^s with the
scale carried, never dropped. There is no float path on an
integer road: no silent rounding, no machine-epsilon dress, no
conversion at the end of a decimal computation, because
computing on decimals and converting afterward is void at
intake — the loss has already happened by then.

The loss is priced, not rhetorical. A double carries 53:1
significand bits; an integer of B bits read through a
float-dress path loses B − 53:1 low bits, guaranteed — at 2^53
the unit itself is gone: 2^53 + 1 reads back as 2^53, spacing
2:1. Every erased bit pays the Landauer floor: 2756:10^24 J
per erased bit at 288:1 K, priced at that seat and no other.
Lightening the code begins by not paying for bits the program
never needed to erase.

## Seat 2 — Canonical serialization instead of default JSON [D]

Records never ride default JSON: the default pair loses key
order, integer width past 2^53 − 1, and float dress in transit.
The desk's seat is canonical serialization — RFC 8785
canonical JSON or RFC 8949 deterministic CBOR, integers at full
width, non-integer numbers refused at intake and staged as
exact (n, s) pairs or ratios, digests taken over the canonical
bytes, round trips verified with the included decoder. A
record that round-trips byte-identical is a record that did
not pay the interchange toll. Default JSON appears at this
desk in exactly one seat: as an exhibit to prove loss.

## Seat 3 — Reversible operations; the dump has a destination [D]

Delete is not an operation at this desk; transfer is. Data is
never annihilated, only transferred or retuned. The working
form is compute–copy–uncompute: compute the result, copy it to
its receiver, uncompute the scratch — the scratch returns to
its prior state instead of being erased into heat. Every
transfer carries four parts, always: magnitude, direction,
receiver, inverse. A send that cannot name its inverse is not
a send; it is a leak with paperwork.

The measured seats from the benchmark, credited to their hands:

- The 2^53 boundary seat [D]: 2048:8192 values dropped bare at
  the boundary in the naive path; 8192:8192 recovered when the
  signed residual rides with the send.
- DEQGT-PHYS-INFO-001 closing 201336:201336 [A, executed at
  ChatGPT's house, graded at the desk]: the full operation
  census conserved, seat by seat.
- Cache eviction 256:256 and dirty writeback 65536:65536
  [A, same execution]: the cache's dump counted whole — a
  writeback is a transfer to a named receiver, not a vanishing.
- The Exact Transfer Gate [D]: 1024:1024 sends accepted exact,
  residual 0:1; a lossy send is refused at the gate, not
  repaired after it.

## Seat 4 — The waste law [H, from the competition stack]

The author's operating stack prices every step before it is
taken, and its waste law is the lightening law in working
dress:

- No recomputation of a standing value. A value once computed
  and sealed is read, not re-derived.
- Dominated states cut on sight; no state revisited; no pull
  priced twice; no no-op steps.
- Retention is append-only and reversible: every version kept
  with its hand and its parent; nothing overwritten, so no
  work is ever paid for twice to recover what a overwrite
  destroyed.
- The waste census is reported per seat, never aggregate-only:
  a total that hides its seats is a dump with a sum on it.

## What lightening is not

It is not fewer features, smaller ambition, or a rewrite. It
is the same computation with its denominators kept, its sends
exact, its scratch uncomputed instead of erased, and its waste
counted per seat. The load that leaves is the load that was
never doing work: the erased bits, the recomputed values, the
silent roundings, and the dumps nobody metered.
