# Seat 35 · Eclipse timing and calendar recovery

2026-12-27 addition to the SYMBIT proof ledger for JOSS review.
Research framing by Hans Lee Simmons. ChatGPT prepared and executed the replay.
This example tests integer recovery and a dated source discrepancy. It does not execute the symplectic census or establish historical forecasting skill.

![Timing differences and date conversion for eclipse 07979](Eclipse_1351_Review.png)

## Two checks

From the repository root, run the offline regression with the Python standard library.

    python3 proofs/seat_eclipse_1351.py

The runner checks the figure and derived residual file against fixed hashes, verifies consecutive IDs and tests all 18,980 positions. For a ritual offset r, annual position a and cycle count c, solve 260c ≡ a − 1 − 97 − r (mod 365). The common factor 5 cancels exactly. The inverse of 52 modulo 73 is 66. Retain the signed round separately to recover the absolute date. A passing regression residual of 0:1 measures agreement with expected outputs. The nominal timing difference for 07979 remains −90 s.

For the full catalog replay use a POSIX shell, curl, sha256sum and Python 3 without optimization.

    sh proofs/eclipse_1351/reproduce.sh

The script downloads six HTML pages. To use local copies instead, pass the absolute directory containing the six names in sources.sha256. A change in source bytes stops the replay. This version regenerates the three original calendar CSVs from build_calendar.py, verifies them against calendar.sha256, and reads them directly instead of unpacking the large ledger archive. It verifies the full pairs digest and the two-column derived table. The temporary workspace is removed on exit. See [output](replay.txt), [sensitivity](sensitivity.txt) and [method](REVIEW.md).

For an optional figure redraw, work in a scratch copy of this folder. Run sh fetch.sh, python3 build_calendar.py, python3 replay_catalog.py, sha256sum -c pairs.sha256, then node figure.cjs with @napi-rs/canvas version 0.1.100. The plot uses display coordinates outside the integer benchmark. Preserve the original PNG for the offline check.

## Provenance and limits

[Eclipse predictions by Fred Espenak, NASA GSFC](https://eclipse.gsfc.nasa.gov/SEcat5/SEcatkey.html) and [Moon Phases Table courtesy of Fred Espenak, AstroPixels](https://www.astropixels.com/ephemeris/phasescat/phases1301.html). Shared authorship limits independence. The [essay](https://eclipse2024.geofisica.unam.mx/wp-content/uploads/2023/04/MexicoDesconocidoNum172_Junio1991-compressed.pdf#page=8) was available as indexed text. Its printed page remains unverified. May 25 and May 28 both advance eight days in proleptic Gregorian conversion. The source dates differ by three days. Historical day labels use one uninterrupted 365-day model. No local visibility or earthquake prediction was tested.

Original review ZIP SHA-256 (provenance only): `1e3d922bb14f96bfe38c1ceb6e53e049a9f8706030775da7a8d9f6d59a718d61`.
