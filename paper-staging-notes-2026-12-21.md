# Paper staging notes — 2026-12-21 (desk fix pass 2)

Staged, finalized by nobody. Everything in this note is a draft at
its seat; the acts that finish these seats are the author's
(§"Hans's acts" in the pass report).

## In-text citation calls — drafted into paper.md on this branch

Against the corrected 15:1-entry bibliography (paper.bib as replaced
in fix pass 1), calls now stand at their natural anchors:

| Bibliography key | Anchor in paper.md |
|---|---|
| simmons_symbit_software | Summary, first sentence |
| rannou1974 | State of the field — "Rannou's idea seat" |
| earn_tremaine1992, earn1994 | State of the field — "Earn and Tremaine's foundation work" |
| levesque_verlet1993 | State of the field — "trajectory-reversal seat" |
| syer_tremaine1995 | State of the field — "lattice dynamics" |
| rein_tamayo2018 | State of the field — "the JANUS line" (the preflight's janus_foil blank) |
| bareiss1968, sylvester1851 | Software design — the elimination sentence |
| rfc6962 | Software design — the Merkle anchor sentence |
| simmons_symbit_dossier | Research impact — the deposit sentence |

Two keys carry no call, by their seats, and the gap is stated rather
than papered over:

- **joss_paper_format** — the format guide governs this document's
  form; it has no natural in-text anchor in the body. Draft call,
  held here for the author's ruling on placement:
  `[@joss_paper_format]` at the References head.
- **rfc8785, rfc8949** — the canonical-serialization standards stand
  behind the ledger's record format, but paper.md carries no
  serialization sentence to anchor them. A call waits on the
  author's sentence, not on the desk's invention.

The leading HTML build note in paper.md now stands below the YAML
front matter, per the preflight's staging note. Body length after
the YAML: 1232:1 tokens, inside the 750:1–1750:1 guidance.

## License-scope clarification — DRAFT, for the author's ruling

As the record stands, unmerged: the package's code seats declare
Apache-2.0 (LICENSE file, pyproject.toml, CITATION.cff, the nested
package metadata all agree), while the embedded master document in
benchmark_handoff/DEQGT_BENCHMARK_HANDOFF.md specifies CC-BY-4.0,
and the deposited dossier (DOI 10.5281/zenodo.24122440) is a
CC-BY-4.0 deposit. Draft clarification, one paragraph, proposed for
the README's citation area at the author's word:

> Scope of licences. The software in this repository is licensed
> under Apache-2.0 (see LICENSE). The authored documents — the
> census dossier and the benchmark handoff record — are the
> author's writings and stand under CC-BY-4.0, the licence of
> their Zenodo deposits. A file that carries its own licence note
> is governed by that note.

No licence file was altered by this pass.

## The tag seat

The local tag v1.0.0 covers 94:1 paths; main at f8adbfbd carries
115:1. The tag predates the proof system and the handoff. Whether
the release is re-tagged at landing is the author's act; the counts
stand here so the seat is visible.

## Placeholders — the author's, listed, filled by nobody

1. paper.md affiliation (YAML) — the author's ruling at posting.
2. paper.md ORCID (YAML) — the author's iD, or the field is removed.
3. paper.md date (YAML) — set at submission.
4. paper.md Acknowledgements — the author's names, or the section
   is removed.
5. The three bibliography VERIFY flags carried in paper.bib's own
   header (the Bareiss page range, the Sylvester venue, the
   Levesque–Verlet page range) — checked against the original
   sources at submission, by the author's ruling.
