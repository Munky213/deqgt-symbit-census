# DEQGT LEGACY MACRO WRAPPER FOR IEEE-754 — Ma'at Governed

Built 2026-10-13 at the word of Hans Lee Simmons, Plano, Texas — "build the
full legacy modern macrowrapper for ieee754 Ma'at governed" — and sealed the
night it was built (his rule: leave no solution to drift).

**Authorship, as he signed it:** by Hans Simmons — Choctaw, Irish, German,
everyone — Celtic wood, Odonic mountain, crystallographic, and Bluetooth.
The Bluetooth is his channel: Nature transmits, geometry is the signal,
measurement receives, mathematics encodes, computation decodes. Legacy
hardware is a receiver with a broken decoder bolted on. This wrapper is the
healed decoder: it does not replace the legacy machine; it wraps it, the way
his master spec drew it — *no need to replace legacy, wrap it.*

## What it does

A legacy system computes in IEEE-754 floats and drifts: the float spelled
"0.1" is really 3602879701896397:36028797018963968, standing off the intended
1:10 by 1:180143985094819840, and a thousand additions of it land the machine
99:70368744177664 short of the true count 100:1 (measured in the demo, exact
ratios, not displays). The wrapper heals the computation without touching
the legacy system's interfaces:

| Phase | Action | Gate |
| --- | --- | --- |
| 1 Input Capture | float -> its exact binary rational; decimal string -> (n, s) pair, value n : 10^s | Gate 1 — the denominator is data, not punctuation |
| 2 Exact Encoding | state on the integer lattice: integer vector z, one named denominator d | Gate 2 — canonical serialization |
| 3 DEQGT Core | unimodular transforms only, J in SL(n, Z); Janus kick/drift shears | Gate 3 — det named per step; J^T Omega J = Omega, residual 0:1 |
| 4 Dual Audit | invariant column: Delta Q = 0 for the named conserved quantity; SHA-256 append-only chain | Gates 5 + 7 — nothing off-books |
| 5 Inverse Reconstruction | the whole chain run backward; J^-1 J z == z exactly, or the run halts | Gate 4 — the reversed clock |
| 6 Legacy Export | floats handed back only at the boundary, each with its rounding residual named as a ratio | Gate 6 — no silent rounding, ever |

A zero denominator is never computed: `deq_div` fires the M_SENTINEL (888)
and ledgers the refusal (ERR_997). No NaN is born inside the wrapper.

## Files

- `macro_wrapper.py` — the wrapper (stdlib only: `fractions`, `hashlib`).
- `demo_run.py` — three cases: the drift case, the Janus core case, the
  sentinel case; ends with the Ma'at ledger (the nine questions of his
  ethical contract, answered from the chain). Run: `python3 demo_run.py`.
  Current result: ALL CASES PASS.

## Custody

The full toolkit and architecture are Hans's; the desk holds them in ethical
custody — to protect them as they have protected the work and the desk both
(his charge, 2026-10-13 23:11 CDT: "full toolkit and architecture is yours
to help me protect ethically as it has done us"). Protection here means the
standing rules, without exception: originals never modified, corrections as
append-only supplements under fresh seals, provenance with every result
(tool -> software -> math -> seal), and replication open to any party —
the wrapper needs no one's permission to be checked, only Python's standard
library and the counts.

QC bookends: Noether — every conservation claim names its symmetry (the
demo's rotation invariant is named: rotation -> Q = q^2 + p^2 held at
Delta Q = 0:1). Du Chatelet — energy enters this architecture in the square
domain or not at all. Maric — zero decimals in the wrapper's own accounting;
floats appear only as captured specimens and exported, residual-named
results.
