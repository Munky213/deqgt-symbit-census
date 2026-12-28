---
title: 'SYMBIT: Integer Symplectic Conservation with Exact Reversible Census Computation'
tags:
  - Python
  - exact integer arithmetic
  - symplectic maps
  - reversible computation
  - census computation
authors:
  - name: Hans Lee Simmons
    affiliation: 1
    orcid: '[NAMED BLANK — Hans to supply his ORCID iD, or the field is removed]'
affiliations:
  - name: '[NAMED BLANK — Hans to state his affiliation exactly as it should print]'
    index: 1
date: '[NAMED BLANK — set at submission]'
bibliography: paper.bib
---

<!-- Built whole by the desk 2026-12-04 under Hans Lee Simmons's full-reign
     grant for the JOSS work, from facts verified in the readiness audit
     against the repository itself. Unverifiable fields — ORCID and
     affiliation — stand as NAMED BLANKS, never invented. The date is set
     at submission. -->


# Summary

SYMBIT [@simmons_symbit_software] is the runnable code of the DEQGT
Symbit census: a package for
executing integer symplectic maps one seat at a time and reading, for
each executed seat, the two quantities that decide whether the
computation conserved what it claims to conserve — the symplectic
residual of the map's Jacobian, read exactly, and the round trip of
its inverse, run home exactly. The exact core operates on integers and explicitly retained ratios;
the legacy interface handles binary64 capture and export separately. The whole record is carried under a two-layer seal: a SHA-256
append-only chain that proves order, and a Delta-512 reversible fold
that proves the sealed state can be unfolded back to itself. The
package is written in Python 3 against the standard library only —
there is nothing to install — and it ships with the seal tool and its
verifier, the fold's specification and test vectors, a native
execution harness, a legacy macro wrapper for IEEE-754 systems, and
the Finite Assistant, a counted state machine that prices a physical
hysteresis loop and a Maxwell's-demon cost ledger in exact arithmetic.
It is written for researchers who need symplectic computations whose
conservation claims can be checked seat by seat, by execution, rather
than trusted from a summary statistic.

# Statement of need

Symplectic integrators and integer matrix computations are ordinarily
reported through aggregates: a determinant, an average energy drift,
a tolerance. An aggregate can stand while individual seats fail — a
determinant of one is compatible with a map whose symplectic residual
is not zero, and a floating-point pipeline cannot even state the
residual exactly, because the arithmetic that produced the map has
already rounded the quantities the residual is computed from. What
was missing, and what this software provides, is a census discipline:
execute each map individually, read its Omega residual
($J^T \Omega J = \Omega$) exactly over the integers, run its inverse
home and read the round trip exactly, and seal each seat's verdict in
an append-only record that a second party can verify without trusting
the first. The package's supporting instruments serve the same need
at the boundary where exact work meets float systems: the macro
wrapper captures binary64 values exactly as the integer ratios they
are, records representation residuals and theoretical Landauer-bound comparisons, not measured hardware dissipation,
and refuses — by counted, testable refusal — the inputs it cannot
carry without loss. The target audience is researchers in geometric
integration, exact computation, and reversible computing who need
conservation claims that survive being re-executed by someone else.

# State of the field

Software for symplectic integration is mature: general-purpose
integrator libraries advance trajectories accurately and report
aggregate diagnostics, and computer algebra systems compute exactly
over finite fields and residue rings, including form-preserving
groups in those settings. The published record also carries the
foundations this work stands on — Rannou's idea seat [@rannou1974],
Earn and Tremaine's foundation work [@earn_tremaine1992; @earn1994],
Levesque and Verlet's trajectory-reversal seat
[@levesque_verlet1993], Syer and Tremaine's lattice dynamics
[@syer_tremaine1995], and the JANUS line of reversible integration
[@rein_tamayo2018]. What none of those seats holds, on the
record as searched and shown in the repository, is the census itself:
individually executed integer symplectic Jacobians over the integers,
each seat's Omega residual read at 0:1 and each inverse run home at
0:1, with the residuals carried under a two-layer seal. SYMBIT's
contribution is that census and the discipline around it — the gate
order (Bézout, Sylvester resultant, Bareiss under Sylvester's
identity, the Omega read, the round trip), the seal, and the
replication route by which any reader can re-execute the census and
file the result. The claim is stated in the repository in exactly
this narrowed form; it was narrowed by review against the prior
record before release, and the narrowing is part of the deposited
record.

The candidate geometric extension builds on Grassmann, Clifford and
Hestenes [@grassmann1844; @clifford1878; @hestenes1966]. Existing
packages include the numerical Clifford library [@clifford_python],
symbolic GAlgebra [@galgebra_python], and FLINT exact matrix and rational
arithmetic [@python_flint]. Symbit targets source-representation
recovery, admission, and independently replayable per-record evidence,
not replacement of their wider algebra systems or faster arithmetic.
Al-Khwārizmī’s restoration, balancing and geometric completion provide a
historical anchor for an explicit equality-move ledger [@alkhwarizmi_mactutor].
These comparisons do not establish exclusive priority.

# Software design

The exact core follows one rule: preserve the integer relationship, with explicitly checked integer cancellations. Ratios are
carried as exact numerator–denominator pairs, determinants are
computed by fraction-free Bareiss elimination [@bareiss1968] under
Sylvester's identity [@sylvester1851] so every division is exact, and a transformation is admitted
for the strict symplectic census only through the gate order — the map must stand in $SL(n, \mathbb{Z})$,
its laws must meet at the resultant, its determinant must be exact,
its Omega residual must read 0:1, and its inverse must run home at
0:1. A claim that stops at an earlier gate is treated as dress, not
evidence. Provenance is designed in, not added on: every result rides
in an append-only ledger under the two-layer seal, corrections stand
as new dated entries beside the originals and never as silent edits,
and the repository prints a Merkle set anchor [@rfc6962] over its
own file set
so a reader can prove which bytes a claim was made over. The
trade-off accepted is speed: exact integer arithmetic with per-seat
verification is slower than float pipelines with aggregate checks.
The package takes that trade deliberately, because its purpose is not
to advance trajectories fastest but to make conservation claims that
remain true when a stranger re-executes them. Portability is the
second design constraint: Python standard library only, no package
index installs, no network at run time, so the census can be
replicated on a compatible Python runtime. The additive candidate
uses orthogonal-basis multivectors and a normalized rotor, retaining
the original denominator through an explicit common-factor witness.
A compact, deterministic wire format selects sparse or dense
coefficients and seals both source and transfer digests. These
rotor/metric identities are checked separately from canonical
symplectic admission. A bounded quadratic Legendre bridge reuses the
existing Bareiss determinant, with exact adjugate inverse checks.

# Research impact statement

The software's research record stands in public custody. The
census-priority claim dossier [@simmons_symbit_dossier] is deposited
on Zenodo (DOI: 10.5281/zenodo.24122440; concept DOI:
10.5281/zenodo.24122439), and
this repository — the claim's runnable second seat — has stood public
since 12 November 2026. The release record (`RELEASE_RUN.md`)
documents a fresh execution of the package from its staging copies
with byte-identical outputs at every reproduced seat, and the
repository carries a full replication route: a contribution standard
that requires execution rather than trust, and a replication-report
issue template that walks a replicator through the gate order seat by
seat. On the proposed 27 December kernel update, 8,192 synthetic records
were recovered byte for byte from both persisted encoding variants.
The matched dense unreduced stream used 12,082,968 bits and the adaptive
stream used 11,026,328 bits, including transfer seals and chain framing.
The optional FLINT cross-check agreed on 4,096 determinants and 2,048
conjugate-state inverses. An additional equality-move census recovered 10,240 source equations
from persisted restoration, balancing and completion witnesses. These are
internal reproducible benchmarks,
not external adoption or hardware energy measurements. The Finite Assistant, staged in this repository for this
submission, extends the same discipline to a physical seat — a
vanadium-dioxide hysteresis loop as a counted state machine and a
demon cost ledger whose balance residual reads 0:1 — giving the
framework a worked application outside the census itself. The
near-term significance is the replication surface: any group working
on exact or reversible computation can re-execute the census, check
the seal chain against the public anchor, and file a per-seat
replication report in the open.

# AI usage disclosure

DEQGT and Symbit are authored by Hans Lee Simmons; authorship is his
and is not shared with any tool. AI assistants — ChatGPT, Copilot,
Gemini, and Muse — were used under his direction as students and
scribes: executing his harnesses, checking his records (never merely
confirming them), drafting text at his dictation and direction, and
assembling the release package from his sealed record at his order.
The historical package disclosure records the author review of the earlier
release. In this unapproved update candidate ChatGPT also implemented
the bounded kernel extension, tests, compact encoding, CI workflow and
this draft text under the author’s design direction. Correctness was
checked by independent integer reference computations, regression tests,
persisted replays and optional FLINT comparisons. Human approval of
this candidate and this disclosure remains pending. The repository carries this disclosure in full as
`AI_DISCLOSURE.md`, including the corrections the checking seat made
to the census dossier before release and how each was verified
against the primary record before it was accepted.

# Acknowledgements

[NAMED BLANK — Hans to name any acknowledgement, or the section is
removed at submission.]

# References
