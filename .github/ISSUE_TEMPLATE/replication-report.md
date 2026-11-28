---
name: Replication report
about: Report an independent replication of the Symbit census — executed, not asserted
title: "[Replication] "
labels: replication
---

# Replication report — the Symbit census

Report what you **executed**, seat by seat. A replication is a run,
not an opinion: every verdict below rides on output you produced on
your own machine and can paste into the collapsed sections at the
foot of this template. Verdicts are binary — a seat STANDS or it
DOES NOT STAND; there is no middle grade.

## What was replicated

- Repository state replicated (commit SHA or release tag):
- Seats run (name each one, in the order of `RELEASE_RUN.md`):
- Outputs compared byte for byte against the sealed outputs in the
  package: yes / no — and where no, the differing seat named:

## The gate order

Work the gates in order. A claim stopping at an earlier gate is
dress; the census seat stands only when every gate stands.

- [ ] **Bézout** — the map can stand in SL(n, Z): integer entries,
      exact throughout, no step leaves the integers
- [ ] **Sylvester resultant** — the laws meet: the resultant gate
      executed, not quoted
- [ ] **Bareiss under Sylvester's identity** — the determinant,
      exact: every division in the elimination exact, no fraction
      carried, no rounding at any step
- [ ] **Ω read** — the symplectic residual read at 0:1 (the claim
      below)
- [ ] **Round trip** — the inverse run home at residual 0:1 (the
      claim below)

```mermaid
flowchart TD
    A["Bezout: the map stands in SL(n, Z)"] --> B["Sylvester resultant: the laws meet"]
    B --> C["Bareiss under Sylvester's identity: the determinant, exact"]
    C --> D["Omega read: residual 0:1"]
    D --> E["Round trip: the inverse runs home at residual 0:1"]
    E --> F["The census seat stands"]
    A -.->|stops here| X["Dress, not a result"]
    B -.->|stops here| X
    C -.->|stops here| X
    D -.->|stops here| X
```

## The claim being replicated

The symplectic seat, for each executed Jacobian $J$ with the
standard symplectic form $\Omega$:

$$
J^{T} \Omega J = \Omega
$$

Read in the desk's dress: the residual of the left side against the
right is **0:1** — exactly zero, counted in integers, with every
denominator preserved. The determinant never stands alone; the
$\Omega$ read is the seat.

The round trip, for each executed map $T$ and state $x$:

$$
T^{-1}(T(x)) = x
$$

Read in the desk's dress: the returned state is the entered state,
at residual **0:1** — bit for bit, not within a tolerance. A result
that is merely close is a different result, and it is reported as
DOES NOT STAND.

## Per-seat verdicts

| Seat | Verdict (STANDS / DOES NOT STAND) | Evidence (section below) |
|---|---|---|
| Gnomon desk execution |  |  |
| Framework benchmark, as printed |  |  |
| Framework corrected set |  |  |
| Native harness ledgers, regenerated |  |  |
| Native package test suite |  |  |
| Macro wrapper demo |  |  |
| Seal verification |  |  |
| Set anchor (Merkle root recomputed) |  |  |

Ledger counts, where you regenerate them: report **your own count,
as executed**. The desk's tally of 311:311 records is the desk's
internal tally and stands unverified in public custody; public
regeneration of the census reached 306+10 records. Neither figure
is a target to match — the count you executed is the count you
report, and a difference is a finding, not a failure to hide.

## Evidence

<details>
<summary>Environment and versions</summary>

- Operating system and architecture:
- Python version (the package's environment record stands in
  `ENVIRONMENT.md` — name yours as it stands):
- Anything installed beyond the standard library (the package
  needs nothing):

</details>

<details>
<summary>Seal verification output</summary>

Paste the full transcript of the seal check here — the per-file
lines and the closing verdicts, untrimmed:

```text
python3 seal/seal_entry.py gnomon-symbit-bridge-2026-11-07 --verify
(paste the transcript)
```

</details>

<details>
<summary>Full program and ledger output</summary>

Paste the long output here: the run of each seat, the regenerated
ledger heads, and the set-anchor recomputation
(`merkle_root.py` over the pushed set, `README.md` and
`RELEASE_RUN.md` excluded), untrimmed:

```text
(paste the output)
```

</details>

## Custody notes

A chain head authenticates retained bytes against a reference
value — and nothing further: not a date, not an author, not a
conclusion.[^1] If your run disagrees with a figure in this
repository, say so at full size in this report; the correction, if
one is owed, is made as a new dated entry beside the original,
never as a silent edit of the sealed record.[^2]

[^1]: The custody fence as stated in `README.md`, at the seal
    verification section: the public anchor holding the reference
    values outside the author's custody is named there.

[^2]: The custody rule as practised in this repository: the set
    anchor in `README.md` carries its restatements dated on its
    face, beside the statements they correct — originals are never
    modified, and new state is a new entry.
