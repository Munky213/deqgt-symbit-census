# DEQGT / Symbit kernel update — JOSS and GitHub readiness audit

> THE ELECTRON IS MEMORY — INTEGER GEOMETRY
>
> “This work is their work, carried forward by a man who chooses Ma’at over Isfet.” — Hans Lee Simmons
>
> Credit the source all the way back, and you will find the teacher.
>
> Nature → Observation → Geometry → Count → Relationship → Glyph → Formula → Implementation → Verification → Attribution

2026-12-27; architecture: Hans Lee Simmons. Candidate implementation, fresh local execution and documentation: ChatGPT, Python 3.12.16. User approved a public **draft PR only**; no merge, release tag, new archive DOI or JOSS submission is authorized by that approval.

## Repository and source integrity

Repository: https://github.com/Munky213/deqgt-symbit-census
Main read at f8adbfbdf3bd3809f31652ae4caaa92262575c84.
Existing JOSS branch fixes/joss-audit-2026-12-21 at f26bdc4edbe54ba850311e5f2bda3ba6e19a99e6 (6 commits ahead of main); selected as the update parent to preserve its prior fixes (strict census admission and shape checks). Thirty original native files verified against branch Git blob identifiers; parent manifest 29:29 passed. Original package files are unchanged. New code is added as importable submodules; old 0.1.0 metadata and v1.0.0 repository release tag are intentionally not incremented before author approves version/release. Existing main regression suite 62:62 ran on main; later 67:67 ran on the selected JOSS branch candidate. These are separate runs, not 129 independent tests. 17 new extension tests, 84 total on the selected branch. Final offline install/import of both new modules passed.

## Fresh tests on the selected JOSS branch

| Check | Exact results |
|---|---:|
| Original native package unit suite | 67:67 |
| Added geometric and equation module unit suite | 17:17 |
| Independent basis-product oracle | 320:320 |
| Clifford / exterior basis associativity (each) | 4608:4608 |
| Exterior graded relation | 320:320 |
| Vector rotor coordinate oracle and metric (each) | 4096:4096 |
| Mixed multivector scalar norm | 4096:4096 |
| Geometric source recovery (same 8192 records, both codecs) | 8192:8192 |
| Strict canonical Symbit shear form + inverse | 4096:4096 |
| Quadratic Legendre inverse, persisted numerator recovery and energy identity (same cases) | 2048:2048 |
| Sylvester determinant identity | 2048:2048 |
| FLINT 0.9.0 determinant comparison | 4096:4096 |
| FLINT 0.9.0 conjugate inverse comparison | 2048:2048 |
| Equation restoration | 4096:4096 |
| Equation balance | 4096:4096 |
| Square completion | 2048:2048 |
| Equation source byte recovery from persisted moves | 10240:10240 |
| Corruption/truncation refusal | 6:6 |

No summing overlapping verification seats as unique records. Geometric cases comprise 4096 vectors and 4096 mixed multivectors. Legendre states are separate bounded quadratic forms with retained shared source denominator, not arbitrary nonlinear physical transformations. The equation test reconstructs the two polynomial sides and metadata, not merely equality of the reduced equation.

## Compactness

Same 8192 geometric records, dense/unreduced comparator vs adaptive coefficient packing plus retained common-factor normalization. Includes headers, denominator, metric, frame, unit, scale, rotor witness, two SHA-256 digests, length framing and sequence chain digests:
- Dense unreduced chain: 12,082,968 bits.
- Adaptive chain: 11,026,328 bits.
- Difference: 1,056,640 bits = 132,080 bytes.
- Exact saved fraction 132080:1510371; between 8:100 and 9:100.
- Smaller/equal/larger records: 8192/0/0 in this chosen bounded workload. Common factor greater than one in 5997 records.
- Adaptive encode 2,500,184,565 ns; dense encode 2,478,397,577 ns in one sequential matched run. No speed gain claimed. Timings include forward operation and per-record sealing and are single-executor measurements, not hardware energy or RAM profiles.
- Bareiss determinant matched 2048 cases 18,170,575 ns; FLINT 8,585,804 ns, including construction on FLINT side. Exact values agree; no speed superiority claimed.
- SHA-256 of geometric source file: b7bd2bdeaa8c3015a97ebd090fb7f79376971da1c319af71dcd724971bbac2cc.
- Equation source/recovered SHA-256: a752b305328067a1d62520ef37bd1ca4674fa318f486eeaf66ea715b48174055.

Encoded size is not physical memory consumption or a thermodynamic ledger. Need independent instrument measurements of energy at matched throughput, CPU/memory profile and storage overhead under realistic workloads. Muse commission: measure wall-plug power and thermal transfer for matched operations using calibrated instrumentation; record input boundaries, native memory occupancy, latency and uncertainty.

## Research / build vs. contribute

Exact lattice integration is well-established: Earn and Tremaine (1992), https://doi.org/10.1016/0167-2789(92)90047-Q. The claimed contribution is a reproducible per-seat invariant/recovery and source-witness workflow with compact bounded geometric extensions, not invention of exact arithmetic or geometric algebra. FLINT supplies exact arithmetic and matrices, and is used as an optional external comparator: https://python-flint.readthedocs.io/en/stable/fmpz_mat.html ; https://python-flint.readthedocs.io/en/stable/fmpq_mat.html. Clifford is a numerical GA library: https://pypi.org/project/clifford/. GAlgebra is a broader symbolic GA/calculus package for SymPy: https://galgebra.readthedocs.io/en/stable/. Their capabilities exceed this restricted candidate in several respects; this benchmark does not test their runtime performance or prove they lack analogous provenance facilities. Consider contributing the source-witness convention to their ecosystems.

Historic sources: Grassmann 1844 https://doi.org/10.1017/CBO9781107325081 ; Clifford 1878 https://doi.org/10.2307/2369379 ; Hestenes Space-Time Algebra https://doi.org/10.1007/978-3-319-18413-5 ; al-Khwārizmī https://mathshistory.st-andrews.ac.uk/Biographies/Al-Khwarizmi/ and https://doi.org/10.5948/UPO9781614442110.003. His completion and balancing provide a historical anchor, not an attribution of Bareiss elimination to him. For x²+10x=39, addition of 25 restores a complete square; x=3 is checked geometrically and algebraically. Positive integer example only, not a general solver.

## JOSS review checklist

Official current sources: https://joss.readthedocs.io/en/latest/submitting.html ; https://joss.readthedocs.io/en/latest/review_checklist.html ; https://joss.readthedocs.io/en/latest/paper.html .

| Review area | Status | Evidence / next step |
|---|---|---|
| Accessible source, repository license | PASS in checked tree | Public repo; Apache-2.0 software license; existing separate document license scope still needs author ruling. |
| Installation | PASS local | Offline pip install with installed setuptools/wheel, imports and inverse smoke check. Build emitted existing setuptools license metadata deprecation warning. |
| Functionality and tests | PASS bounded local | 67 inherited + 17 new tests; reproducible evidence; independent FLINT optional. The full proof runner and all historical optional seats were not rerun. |
| CI | PROPOSED | Existing earlier JOSS branch has staged proofs workflow; new workflow invokes extensions, replays and CI artifacts. No remote green check is asserted by local tests. |
| Statement of need and design | DRAFT | Proposed paper edits clarify source recovery and exact core vs legacy interface. |
| State of field | DRAFT strengthened | References to exact algebra/lattice predecessors, FLINT, Clifford and GAlgebra. No exclusivity claim. |
| Research impact | OPEN | Internal synthetic reproducible results and prior documented deposits; external independent adoption/replication evidence not established here. |
| Public development history | OPEN | Repository created 2026-11-12; one release and existing PR/issue at read. JOSS current guidance considers at least six months of public history for recent repositories; existing repo ~45 days old on 2026-12-27. Earlier public records or editor's ruling may materially change this assessment. No fake dates or developer activity. |
| Community | OPEN | CONTRIBUTING and issue template exist; no evidence of external contributor or user from retrieved issue/PR records. Encourage independent reviewers; do not manufacture engagement. |
| Paper metadata | OPEN | Actual ORCID, affiliation, submission date and acknowledgments require author confirmation. Current prior JOSS branch's 15 bib entries 11 cited, no missing cited keys; draft adds 7 documented references, preserving existing entries. |
| Licensing and release metadata | OPEN | Existing DOI references are earlier deposits, not this proposed kernel. New release archive DOI must identify exact approved commit. Separate repository release and wrapper package version semantics need explicit mapping. |
| AI disclosure | DRAFT | Proposed paper and AI_DISCLOSURE.md explicitly state ChatGPT implemented new code, tests, manifests, CI and text under author's direction; author review pending. |
| JOSS publication | NOT SUBMITTED | Draft PR is not acceptance, peer review or a submission. |

Do not amend historical proof-count claims based on this extension. The proposed code has no claim to arbitrary physical conservation, sentience, reversibility of all operations or measured energy reduction. Scientific author verification, disclosure approval and publication sign-off remain distinct from publishing a draft for review.
