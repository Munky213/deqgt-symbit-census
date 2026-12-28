# Public release gate register — 2026-12-27

Status: REVIEW CANDIDATE, NOT FINAL RELEASE. AI-assisted audit under author direction.
Pinned evidence: PR 2 e55963eae276f07b7d327105c4406bf355c03cbf; PR 3 8066f6dea974a8f1d38939e2f9207a0cdee05065.
Main LICENSE blob 261eeb9e9f8b2b4b0d119366dda99c6fd7d35c64; CITATION.cff blob ee9ae61d431bb4ff955ea390bfd21444657e63a1.
PR 2 AI_DISCLOSURE.md blob 650db4b6d570338e17f612f9388b3e16ee5aa596.
PR 2 equation kernel blob c6410c05b6933aa7f50a5972a3a090abb4412f4b; geometric kernel blob f85f1eb9f6926432ae7973f5d2fee3bb70f368f5.

Fresh remote metadata inspection: PR 2 workflow runs 52154904916 and 52154904999 both completed successfully. This is not a fresh local execution. Both PRs were draft and unmerged at inspection. No final release authorization inferred.

## Gates
- G1 history reconciliation: OPEN; integrate both branches without rewriting historical evidence.
- G2 license: PARTIAL; Apache-2.0 text and citation verified, separate document scope and patent receipt open.
- G3 integer core: PARTIAL; two extension modules inspected for assert statements (none found); whole core audit open.
- G4 recovery: historical 8192 geometric and 10240 equation records; fresh integrated replay open.
- G5 boundary: historical refusal tests; optimized-mode and resource-limit tests open.
- G6 invariants: historical 4096 canonical Omega and inverse checks; integrated replay open.
- G7 FLINT: historical 4096 determinant and 2048 inverse comparisons; matched latency/memory replay open.
- G8 security: OPEN; crash consistency, malicious inputs, resource bounds.
- G9 custody: PARTIAL; pinned Git blobs, not a signed release or independent timestamp.
- G10 reproducibility: PARTIAL; two remote workflows successful at pinned PR 2 head; integrated clean install open.
- G11 independent human replication: OPEN.
- G12 publication: OPEN; author validation, version/DOI, JOSS eligibility and submission.

No aggregate PASS. Historical counts overlap. Calendar catalog consistency is not earthquake prediction. Hardware energy and priority claims remain unverified. No patent deadline asserted.

## Refutation protocol
Test denominator and scale removal, bit flips, nonfinite and malformed inputs, overflow, witness substitution, ledger mutation, determinant-one nonsymplectic matrices, noncommuting inverse order, python -O, interrupted writes, FLINT parity, clean install, independent human replay and prior-art counterexamples. Record input, operation, inverse, recovered state, invariant, executor, environment and hashes; preserve failures. Test against trusted external digest, not only a self-consistent rewritten chain.

## External requirements
https://joss.readthedocs.io/en/latest/submitting.html
https://joss.readthedocs.io/en/latest/review_checklist.html
Current JOSS screening requires more than six months public active development and human validation of AI-assisted work. Do not claim eligibility before checking. AI assisted this register; human review pending.
