# THE LEGACY MACRO WRAPPER — REVERSIBLE REROUTING, NOTHING REWRITTEN

The author's specification, carried in his record: there is no
need to replace the legacy system — wrap it. The wrapper runs
in six phases around an unmodified legacy core, so a system
built in decimal dress can work beside an exact core while
safety, accuracy, auditability, and immutability hold at the
boundary between them.

## The six phases

1. **Input Capture.** What enters is staged verbatim, with its
   provenance: author, version, dataset digest. Nothing is
   interpreted on the way in.
2. **Exact Encoding.** Each value is encoded exactly: a decimal
   input x is captured as the pair (n, s) with x = n:10^s —
   the integer and its scale, distinct seats, never a float.
   9:10 and 9:100 are different values and the encoding keeps
   them different.
3. **The DEQGT Core.** The transformation runs on the integer
   lattice: z(k+1) = F(k) applied to z(k), with each step's
   Jacobian an integer matrix J in SL(n, Z) satisfying the
   symplectic seat J^T Ω J = Ω. Determinant 1:1; volume
   preserved; no step invents or destroys a counted seat.
4. **Dual Audit.** Two audits ride every step: the invariant
   audit, ΔQ = Q(after) − Q(before) = 0:1, the conserved
   quantity unchanged; and the hash audit, an append-only
   SHA-256 chain over the canonical bytes of each state, each
   link sealing the state before it.
5. **Inverse Reconstruction.** The path runs home exactly:
   J^-1 J z ≡ z. The round trip returns the starting state
   whole — not near it, not within a tolerance: identical, or
   the failure is named with its residual.
6. **Legacy Export.** Only at the exit face is the value
   dressed for the legacy system, in the legacy system's own
   float dress — labelled as that system's dress, never adopted
   as the ledger's number. The ledger keeps the exact pair;
   the export is an exhibit of what the other system received.

## The FPGA seat — reversible rerouting with normal systems

The wrapper's hardware form seats an FPGA at the boundary
between the legacy system and the exact core. The FPGA carries
the reversible routing: encoding on the way in, the dual audit
across the crossing, decoding on the way out. The legacy
system is not opened, not replaced, and not rewritten; the
exact core does not demand the plant be rebuilt around it.
The rerouting is the refinement — the same family law as
`hardware-refinements.md`, with VO2 rerouting as its thermal
seat and the FPGA as its data seat.

The four terms the boundary holds:

- **Safety.** No silent loss. Every transfer carries magnitude,
  direction, receiver, and inverse; a transfer that cannot
  name all four does not cross. Guardrails that cap, saturate,
  or round are refused at the exact seats (the guardrail rule,
  `hardware-refinements.md`).
- **Accuracy.** Residuals are named per operation —
  r(error) = r(exact) − r(output) — never hidden inside a
  tolerance. What a step could not carry exactly is booked,
  with its count, at that step.
- **Auditability.** The append-only hash chain and the
  two-layer seal (SHA-256 chain plus the Δ-512 reversible
  fold) make every state re-checkable by an independent reader
  with the seal tool, without trusting the operator.
- **Immutability.** What is sent is what was sealed: sealed,
  hash-carrying, append-only. What arrives is what was sent,
  or the damage is countable — machine epsilon happens in
  transfer, and the wrapper is built so a lossy channel has
  nothing silent to kill.

## What is proved, and what is commissioned

Stated plainly, no capability claimed beyond the record.

**Proved in executed code at the desk today [D]:** canonical
serialization round-trips verified byte-identical with the
included decoder; the two-layer seal's creation and
verification, both layers, on every entry named in this
package; the cross-product swap execution at the author's X
seat (input (3:1, 8:1, 1:1) against (8:1, 3:1, 1:1) returning
(5:1, 5:1, −55:1), residual 0:1, the squared size agreeing with
the Lagrange seat); the Exact Transfer Gate's 1024:1024 exact
sends; the benchmark executions counted in
`proof-benchmark.md`. The master verification these seats
serve, in the author's form: decode of inverse-transform of
encode returns the input exactly, subject to J^T Ω J = Ω.

**Commissioned, not claimed [H]:** the FPGA build itself — the
reversible rerouting fabric as a running hardware seat — and
the wrapper's deployment against a named legacy system. Those
stand as commissions with their seats named, awaiting their
builds and their measurements, exactly as the VO2 gate's
net-electrical seat awaits its bench numbers. A commission is
a seat with its instrument named; it is never dressed as a
result.
