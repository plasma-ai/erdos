---
name: ramsey_theory/vinnor_2026_bondy_erdos_bound_three_colour_ramsey_numbers_cycles
title: "vinnor: The Bondy–Erdős bound for three-colour Ramsey numbers of cycles"
desc: |
  The Lean proof published by vinnor establishes the Bondy–Erdős bound
  $R_3(C_n)\le4n-3$ for every cycle length $n\ge4$.
license: MIT
created: 2026-12-20T02:39:18Z
updated: 2026-12-22T05:02:36Z
---

# vinnor: The Bondy–Erdős bound for three-colour Ramsey numbers of cycles

[[ramsey_theory/_index|..]]

[[ramsey_theory/vinnor_2026_bondy_erdos_bound_three_colour_ramsey_numbers_cycles/evidence/_index|evidence/]]: Lean source, reproduction and review records for Problem 556.

[[ramsey_theory/vinnor_2026_bondy_erdos_bound_three_colour_ramsey_numbers_cycles/theorem_1|theorem_1]]: For each $n\ge4$, every three-coloring of the edges of $K_{4n-3}$
has a monochromatic simple $n$-cycle.

***

**Source.** The account `vinnor`, *The Bondy–Erdős bound for three-colour Ramsey
numbers of cycles*,
[written proposal](https://github.com/vinnor/proof-ledger/blob/5c6ee46e8eeaf026ee09a6de0111f470c402ca18/erdos/erdos-556/erdos-556.tex)
and
[Lean development](https://github.com/vinnor/proof-ledger/tree/76eb2acc6d9888f388fe8d6e65523c21ba123f00/erdos/erdos-556),
both published on 14 December 2026. The associated
[Hexagon record](https://hexagonmath.org/2612.02398v1), 15 December 2026,
titles the work *A Machine-Verified Proof of the Bondy–Erdős Bound
$R_3(C_n)\le4n-3$ for All $n\ge4$ (Erdős Problem #556)*.

**Credit.** The project README credits `vinnor` with designing and
directing the research system. GPT-6.3 Astra agents developed and
checked the written argument. Codex helped with exposition and
typesetting. A separate team of Astra agents formalized the bound.

**Held source.** The [archive](evidence/assets/erdos_556_formalization.tar.gz)
contains 174 files from `vinnor/proof-ledger` at
`76eb2acc6d9888f388fe8d6e65523c21ba123f00`. It includes `LICENSE` and the
entire `erdos/erdos-556/lean` project. The manuscripts, fonts, scripts
and audit records outside this project and all other projects are omitted.
Lake fetches the external dependencies separately.

**Rights.** The repository's MIT license, copyright 2026 vinnor, covers
the held source. Plasma AI retained the
[license](evidence/assets/comparator/LICENSE) with its
[standalone challenge](evidence/assets/comparator/Challenge.lean), which
keeps the source definitions and theorem statement and replaces the proof
with a placeholder. The separate Hexagon record lists CC BY 4.0. The
license and record were checked on 22 December 2026.

**Bears on.**
[[ramsey_theory/vinnor_2026_bondy_erdos_bound_three_colour_ramsey_numbers_cycles/theorem_1|Theorem 1]]
proves the modified Statement of
[[../wiki/problems/ramsey_theory/E0556/_index|Problem 556]].
The written proposal treats even lengths by cycle extension and weighted
paths. For odd lengths it analyzes induced bipartite subgraphs and the
placement of vertices outside them.

**Read status.** Proof verified for `Erdos556.erdos_556` by
[[ramsey_theory/vinnor_2026_bondy_erdos_bound_three_colour_ramsey_numbers_cycles/evidence/verify/replay_receipt|kernel replay]]
and
[[ramsey_theory/vinnor_2026_bondy_erdos_bound_three_colour_ramsey_numbers_cycles/evidence/verify/statement_fidelity/grade|graded statement review]]
on 22 December 2026. See the
[[ramsey_theory/vinnor_2026_bondy_erdos_bound_three_colour_ramsey_numbers_cycles/evidence/_index|evidence]]
and [replay script](evidence/util/replay.sh). The printed theorem and
audit notes were read on 20 December 2026. The check of the formal proof
does not verify the manuscripts' calculations or the certificate generator.
