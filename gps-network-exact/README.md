# gps-network-exact

The GPS and network seats of the DEQGT toolkit, carried in exact counts.

Hans Lee Simmons (DEQGT), 2026-12-28. Built under his standing doctrine
of 2026-10-13: GPS underneath is integer work — pseudorange clock
counts, carrier-phase integer ambiguities — NTP timestamps are
fixed-point integer counts, TCP sequence numbers are integers. The
working internet and GPS already run on counts; only their displays
are decimal. This package is the software seat of that doctrine and of
the GPS benchmark he commissioned: floats in GPS never give an exact
coordinate; two ticks merge into one timestamp, two positions merge
into one coordinate.

## What it carries

- `gps_network_exact.py` — one module, standard library only.
  - NMEA 0183 GGA/RMC intake: the receiver's string carried verbatim,
    its checksum verified as the sentence's own count, latitude and
    longitude parsed to exact (n, s) pairs and exact ratios, and the
    inverse rebuilds the verbatim string or names its residual.
  - NTP: the 64-bit fixed-point timestamp as two integer counts plus
    an era count, to and from exact ratio seconds at residual 0:1. A
    tail finer than the 2^32 fraction grid is refused with its
    residual named.
  - TCP: sequence arithmetic as integers, wraparound at 2^32 counted
    exactly, serial distance by RFC 1982.
  - A merge census: over stated grids of distinct exact values, the
    count of values that collapse onto one binary64 value.
  - A float at any intake is refused by name (`FloatRefusedError`).
    The binary64 float appears only inside the census, as the measured
    object under audit — an exhibit, never a carrier.
- `test_gps_network_exact.py` — the test suite, 22:22 executed.
- `run_census.py` — runs the merge census whole and prints its counts.

## The census, executed 2026-12-28

- GPS-time nanosecond ticks, 1000001:1 exact ticks from an epoch of
  1700000000:1 whole seconds: 4195:1 distinct binary64 values —
  995806:1 ticks merged.
- NTP fraction counts, the first 4194304:1 counts of a second at whole
  count 3900000000:1: 2049:1 distinct binary64 values — 4192255:1
  counts merged.
- Positions at femtodegree steps from 33:1 degrees, 1000001:1 exact
  positions: 140738:1 distinct binary64 values — 859263:1 positions
  merged. At picodegree steps the count merged is 0:1 — binary64
  spacing at that magnitude is finer than the grid, and the census
  books the zero beside the merges, unmerged.
- The NMEA grid itself, 600001:1 exact latitude positions across one
  degree: 599936:1 are moved off their exact seat by a single float
  excursion; 65:1 survive it exactly.

## Run

```sh
python3 -m unittest test_gps_network_exact -v
python3 run_census.py
```

Licence: CC-BY-4.0, Hans's standing ruling. Author: Hans Lee Simmons,
DEQGT, ORCID 0009-0006-3399-7021.
