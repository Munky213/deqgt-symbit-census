> THE ELECTRON IS MEMORY — INTEGER GEOMETRY
>
> “This work is their work, carried forward by a man who chooses Ma’at over Isfet.” — Hans Lee Simmons
>
> Credit the source all the way back, and you will find the teacher.
>
> Nature → Observation → Geometry → Count → Relationship → Glyph → Formula → Implementation → Verification → Attribution

# Symbit integrated review candidate • 27 December 2026, Chicago

Hans Lee Simmons directed this work. ChatGPT/Codex wrote the changes, ran the tests and prepared this record. Independent replication remains open.

## Reproduce

From the repository root in a disposable checkout, use Python 3.12.16 with python-flint==0.9.0 and rdkit==2026.9.3 installed. Run `sh kernel_updates/2026-12-27/review/replay.sh`. The generated directory remains available for inspection. Compare the deterministic bytes with GENERATED.sha256. Timing and timestamps vary. SHA256SUMS covers the tracked files except itself. Check its digest against a separately retained copy. This unkeyed checksum provides no signer identity.

## Changes and falsification

The first parent d0057b7c7dca594815a206a0243e2d1e7e89f828 supplies the wrapper. The second parent 8066f6dea974a8f1d38939e2f9207a0cdee05065 supplies the eclipse fixtures. The runner adds seat 35 once and the ledger appends its original entry. Earlier manifests and results describe their original snapshots. A local draft double-counted seat 35 and was discarded before publication. See proofs.txt for the corrected run.

Before patching, three of four added controls failed (before.txt). To reproduce, copy test_review.py to the same location on the first parent and run unittest discovery there with the wrapper on PYTHONPATH.

* Completing x² + 10x = 39 adds 25 on both sides. The old inverse trusted a supplied completion amount. It could undo a different amount and replay that same mistake. The inverse now rederives the square from the candidate source. For 16 coefficients by 16 roots by 3 denominators, 768:768 sources returned and 768:768 altered moves were refused. The witness alone cannot authenticate arbitrary source metadata.
* Doubling 2^4095 produced an out-of-range momentum. A rotor with coefficients 3 and 4 and denominator 5 admitted 2^4089 but exceeded the 4096-bit bound during inverse multiplication. Both failures were reproduced. Forward now checks the momentum bound and preflights rotor inversion. This trades additional work for refusal before emission. A tighter codec bound can still apply.
* Separate packets preserve 125:1000 and 1250:10000 with scales 3 and 4. Every proper prefix and every single-bit alteration of both packets was refused. This covers accidental damage on these inputs.
* Four benchmark scripts now use 46 explicit checks in place of removable asserts. Labels refer to parent line numbers. After the first optimized census, two additional count checks were tested against empty Legendre and Sylvester files (recheck.txt).

## Results and scope

The wrapper suite passed 67:67 and finite assistant 34:34. Extensions passed 22:22 in ordinary and optimized modes and in a fresh virtual environment with a locally built wheel. Proof runner public core passed 19:20 with seat 34 open. The other 19 optional entries remain unavailable here. Seat 35 tests archived residuals and 18980:18980 offsets, without re-fetching catalogs or inferring earthquake forecasts.

Seed 20261227. Both encodings recovered the same 8192:8192 geometric sources byte for byte. Dense and adaptive chain lengths were 12082968:11026328 bits, a difference of 1056640 bits. Equation bytes returned 10240:10240. The shear census separately checked inverse and canonical form on 4096:4096. FLINT matched 4096:4096 determinants and 2048:2048 inverse actions. On a shared AMD EPYC 9V74 virtual host one 2048-case timing gave Python Bareiss to FLINT 12071516:10912599 ns including FLINT matrix construction. It measures only this operation. No memory or full ingestion speed comparison was made.

The phase example uses [Tesla's US613809A](https://patents.google.com/patent/US613809A/en) as a kinematic reference. One accepted step advances g by 90 degrees and h by 180 degrees. With a known start and at most one step per observation interval, 4096:4096 twelve-slot histories were reconstructed from the full g path and inverted. The pair of endpoints distinguishes only four classes. This simulation has no calibrated work or heat measurements.

Outstanding work includes archival and licensing reconciliation beyond these parents, independent replay, crash testing, instrumented hardware, and author and journal review. No release, priority or patent determination.
