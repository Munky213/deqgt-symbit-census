# Contributing — replication first

This repository is the runnable code of the DEQGT Symbit census,
released open by its author, Hans Lee Simmons, at no price. Its
author's standing invitation is not agreement — it is replication.
The strongest contribution an outside party can make is an
independent run of the package, reported whole: what stood, what
did not, and the output that shows it.

## Contents

- [The verification standard](#the-verification-standard)
- [How to replicate](#how-to-replicate)
- [The graded record this repository carries](#the-graded-record-this-repository-carries)
- [Dress rules for contributed records](#dress-rules-for-contributed-records)
- [The custody rule](#the-custody-rule)
- [What a contribution looks like](#what-a-contribution-looks-like)

## The verification standard

**Execute, don't trust.** No figure in this repository asks to be
believed. Each one names the run that produced it, and the package
ships the code, the sealed outputs, and the verifier so any party
can re-derive it. A claim that cannot be executed from the package
is reported as such — that report is itself a contribution.

Verdicts are binary: a seat STANDS or it DOES NOT STAND. Composite
claims are split into their exact seats and each seat graded on its
own evidence. There is no middle grade, and a discrepancy is stated
at full size, never smoothed over.

## How to replicate

1. Take the package as it stands (clone, or the release tag) and
   read [`RELEASE_RUN.md`](RELEASE_RUN.md): it records the fresh
   execution of every seat from the staging copies that ship here,
   with the exact commands and their verdicts.
2. Run the seats yourself, in that order, from the package root —
   the commands also stand in [`README.md`](README.md), at *How to
   run it*. Compare your outputs byte for byte against the sealed
   outputs shipped in the package (`gnomon/`, `framework_benchmark/`,
   `framework_corrected/`, `native_harness/results/`).
3. Verify a seal entry with the shipped verifier:

   ```sh
   python3 seal/seal_entry.py gnomon-symbit-bridge-2026-11-07 --verify
   ```

4. Recompute the set anchor with `merkle_root.py` over the pushed
   file set, `README.md` and `RELEASE_RUN.md` excluded (the two
   files that print the anchor), in sorted path order, and compare
   it against the root printed in `README.md`.
5. Count the populations as [`POPULATION.md`](POPULATION.md) states
   them — executions, distinct matrices, distinct states, and
   state-space cardinalities are different nouns, kept separate
   everywhere, and no total is ever formed across populations. What
   is reconciled, and what remains open, stands in
   [`RECONCILIATION.md`](RECONCILIATION.md).
6. Report the run through the replication issue template,
   [`.github/ISSUE_TEMPLATE/replication-report.md`](.github/ISSUE_TEMPLATE/replication-report.md):
   the gate order as a checklist, per-seat verdicts, and the long
   evidence in its collapsed sections. A report that names a seat
   DOES NOT STAND, with the output that shows it, is worth as much
   to this record as one that confirms.

This route is the Outside Replication Kit route in repository form:
the same seats, the same order, the same standard — work the
package, not the prose about the package.

## The graded record this repository carries

Stated at the size the sealed record carries, so a contributor
knows what is being replicated:

- The native package test suite stands at 46:46, run and sealed;
  the Finite Assistant suite at 29:29.
- The native harness ledgers stand closed at 311:311 records at the
  desk's internal tally — **the tally stands unverified in public
  custody**; public regeneration of the census reached 306+10
  records. The tally never prints as a public result.
- Symbit Levels 0 through 3 stand held, Level 3 verified in
  simulation. The Level 4 physical run fired on IQM Garnet on
  2026-11-27, at the author's act: the round trip STANDS at the
  mode; the forward face DOES NOT STAND as a clean mode
  confirmation. Both faces stand — it is stated as neither a
  capability gap nor an unqualified achievement.
- The author's work is open domain by his ruling of 2026-10-28.
  Patents are never evidence at any seat in this record.

## Dress rules for contributed records

Every record contributed to this repository — an issue report, a
correction note, a run log — rides in the repository's own dress:

- Integers and ratios only. Ratios are written N:D. No decimals
  and no percentages stand in a contributed record; a figure that
  arrives in decimal dress is restated exactly (as a ratio or an
  exact (n, s) pair) beside its original, never silently adopted.
- Denominators are never deleted, and nothing is silently rounded.
  A residual is named, at its exact size, or the record does not
  ship.
- Powers of ten are written as powers (10^6), never as longhand
  zeros.
- A number that appears in two places carries the same value in
  both, or an explicit, named difference. If a summary and a table
  disagree, the executed output governs and the summary is
  corrected beside the original.

## The custody rule

The sealed record is append-only. Originals are never modified:

- A correction is a **new entry beside the original**, dated on its
  face — the set anchor in `README.md` carries its restatements
  exactly this way, and [`RECONCILIATION.md`](RECONCILIATION.md)
  states its open seats rather than filling them.
- If a seal verification returns FAIL on an old entry, that is the
  seal working — it is tamper evidence, not breakage. Report it at
  full size; the changed state is sealed as a fresh entry, and the
  old entry stands untouched.
- Nothing vanishes silently: a file, figure, or seat removed from
  the current statement is named, with the reason, in the record
  that removes it.

## What a contribution looks like

- [ ] An independent replication report, filed through the
      replication issue template, with executed output
- [ ] A discrepancy report: the seat, the figure as printed, the
      figure as executed, and the run that separates them
- [ ] A correction offered as a new dated entry beside the
      original it corrects
- [ ] Code that reproduces the sealed outputs byte for byte — or
      that names, at full size, the seat where it does not

Questions of interpretation go to the same standard: produce the
run. The desk grades from the executed record, and an honest
DOES NOT STAND moves the record further than an unexamined
agreement.
