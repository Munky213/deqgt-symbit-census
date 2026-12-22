# Elemental harness fixtures — provenance

Packaged 2026-12-21 (desk fix pass on the Codex JOSS preflight,
seats 13–14) so the public core carries its own inputs at relative
paths. Before this packaging the harness stood only at an
author-specific desk path, and a clean export could not compute the
118:118 and 17:17 results at all.

Source seat: the ChatGPT evidence package of 2026-12-10,
`research_notes/chatgpt-evidence-2026-12-10/work/electron_memory_research/`
at the author's desk; seal entry `chatgpt-evidence-benchmark-2026-12-10`,
chain head `cf35151d8c3e1e3ed30a5dc98f028d05247a4a794bc571553176544f8f2d355e`.

The four files are byte-identical copies of the custody files; their
SHA-256 digests are the custody anchors asserted by
`proofs/seat_elemental.py`:

| File | SHA-256 |
|---|---|
| benchmark.py | e820acba168f20fc121886cb001cc0dfc8d5eeaff2e4b77e11de9bed86b7f515 |
| elements_118.csv | ee5214b014cb767ca2747795730bc49547ac09c5a2594733d54cd77818b6aada |
| reaction_benchmarks.json | 505f57afad6038fc9eea521bb02e3f0ced20f4c3a1a0f67bbb68f4392dbcc75a |
| ledger.json | 70136a7bdedcae981442da797001b6bfebb727bdaf81478567ffbd3cd9b3ac2c |

The harness's element seat requires RDKit. That dependency is this
extension's own seat: the runner names it, and where no RDKit-carrying
Python stands, the seat degrades to custody verification with the
verdict NOT RUNNABLE HERE — never a silent pass. The bookkeeping is
formal only; physical validation is NOT RUN, and that fence rides the
ledger lines 13 and 14 themselves.
