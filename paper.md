---
title: 'SYMBIT: Exact checks for integer symplectic maps'
tags:
  - Python
  - exact integer arithmetic
  - symplectic maps
  - reversible computation
authors:
  - name: Hans Lee Simmons
    affiliation: 1
affiliations:
  - name: '[Author to confirm submission affiliation]'
    index: 1
date: 21 December 2026
bibliography: paper.bib
---

<!-- Draft date above. Set the date at submission. Add a verified
     ORCID if the author wishes. Confirm the affiliation and human
     validation statement before submitting. -->

# Summary

Computer simulations often move a system through a sequence of states. One
way to test the calculation is to ask whether stepping backward restores
the starting state and whether the map preserves the geometric relationships
it was designed to preserve. SYMBIT is a Python toolkit for running these
checks on discrete maps represented by integers. It records the two checks
separately, along with the inputs and results, so a reader can rerun a
specific case rather than relying on a reported total. The repository
includes examples, tests and a command-line verification suite. The earlier
software archive [@simmons_symbit_software] predates the reviewer checks
described here.

# Statement of need

Researchers in geometric computation and numerical reproducibility need
to distinguish useful numerical approximations from exact statements
about a specified discrete map. For an integer phase-space transformation
with Jacobian $J$, determining that its determinant is one does not
generally establish the symplectic condition $J^T\Omega J = \Omega$.
Likewise, recovering a state through the inverse does not establish
symplecticity. The two can be tested independently for a constructed map.
Neither property by itself verifies agreement with a physical trajectory
or conservation of its physical energy.

Another distinction appears at input and output. For example, the pairs
125:1000 and 1250:10000 represent the same number. Recovering that number
does not recover the input pair. When source representation is part of the
record, an interface must retain sufficient information, such as the
original pair and its scale. SYMBIT keeps the source-capture question
separate from the exact calculation, so a conventional numerical interface
can be checked without pretending that the code can recover data rounded
before capture.

# State of the field

Rannou studied discrete area-preserving maps [@rannou1974]. Earn and
Tremaine developed lattice maps that can be iterated in integer arithmetic
[@earn_tremaine1992; @earn1994]. Levesque and Verlet applied time-symmetric
integer methods to molecular dynamics [@levesque_verlet1993], and Syer and
Tremaine applied lattice phase space to stellar dynamics
[@syer_tremaine1995]. JANUS is a software implementation aimed at
bitwise-reversible gravitational N-body integration [@rein_tamayo2018].
These works establish relevant methods; SYMBIT does not claim to originate
integer or reversible integration.

The build was motivated by a different unit of work. Instead of adding
an integrator to an N-body simulator, the author wanted a small stand-alone
tool that checks individual transformations, keeps their source states
and records, and allows another reader to reproduce the verdict. A
computer algebra library can provide an exact determinant, but that alone
does not require the independent form and recovery checks or preserve
the input representation for review. The contribution is a reproducible
workflow tying those checks together for the packages and fixtures
distributed with this repository, not a new determinant algorithm.

# Software design

The strict verification path represents the integer state and, where
applicable, the common denominator separately. Bareiss elimination uses
integer-preserving determinant calculations [@bareiss1968], drawing on
identities for minors [@sylvester1851]. The strict path checks the
symplectic form entry by entry, applies the forward transformation, and
compares the recovered coordinates with the source after the inverse.
Readers should use the strict path when evaluating a symplectic claim;
a determinant check alone is an intentionally weaker test. Binary64
input capture and comparison controls are outside the integer
transformation itself. Numerical conversion residuals are differences
in representation, not measurements of physical heat or energy.

The project favors per-case evidence and inspectability over speed.
The Python standard library is sufficient for the modular determinant
benchmark, and exact integers can grow with dimension and coefficient
size. The optional elemental extension of the full check suite uses
RDKit. The separate run summaries distinguish executable public tests,
unavailable historical evidence, and open work. A historical
927-case fixture is not included and is not marked as passing.

The entry points and the dependency notes are in
[`PROOFS_README.md`](PROOFS_README.md). From the repository root,
`python3 framework_corrected/reviewer_modular_census.py` runs a seeded
public determinant comparison. One path reconstructs the determinant
from modular arithmetic; separate implementations use exact Bareiss
elimination and rational elimination. Duplicate rows and row swaps also
provide cases for which the expected zero or sign follows from the matrix
geometry.

# Research impact statement

The software was used for the author's integer-map census and its
reproduction materials. The dossier is distinct from the archived
software [@simmons_symbit_dossier; @simmons_symbit_software]. The
[public verification run](https://github.com/Munky213/deqgt-symbit-census/actions/runs/50933789740)
records successful wrapper, Finite Assistant and proof-runner steps for
the updated reviewer code. The new determinant benchmark reports 309
dense matrices, 309 singular matrices and 309 row-swapped matrices.
It also checks whether each of those same 927 cases rejects an
intentionally incorrect determinant; that control does not double the
number of matrices. The original 927-case result is a separate historical
record, not replaced or reproduced by these newly generated cases.

A concrete near-term use is to compare an exact arithmetic implementation
against these documented geometries and controls, or report a failed
transformation together with its source representation and exact
residual. The repository provides a replication-report issue template
and contribution instructions. The evidence here is an author-led
research application with reproducible test materials; it does not
establish external adoption.

# AI usage disclosure

Hans Lee Simmons set the scientific and software design decisions,
including the use of exact numerator and denominator records, the
separation of form and inverse checks, and the evidence to keep for
reproduction. The project's historical disclosure records ChatGPT,
Copilot, Gemini and Muse as aids in execution, checking, drafting and
packaging. For this reviewer update, OpenAI ChatGPT/Codex prepared the
determinant checks and manuscript edits and verified them by exact
reference calculations, clean-checkout replay and citation comparison.
Unavailable historical model versions are not inferred. The author must
verify the final disclosure and validate the final candidate before
submission. See [`AI_DISCLOSURE.md`](AI_DISCLOSURE.md) for scope and limits.

# Acknowledgements

The author reports that this work was self-funded.

# References
