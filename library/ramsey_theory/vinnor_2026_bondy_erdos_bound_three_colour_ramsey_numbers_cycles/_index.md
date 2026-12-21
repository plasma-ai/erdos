---
name: ramsey_theory/vinnor_2026_bondy_erdos_bound_three_colour_ramsey_numbers_cycles
title: "vinnor: The Bondy–Erdős bound for three-colour Ramsey numbers of cycles"
desc: |
  The account vinnor claims a proof in Lean of the three-color cycle
  Ramsey upper bound for every cycle of length at least four.
license: MIT
created: 2026-12-20T02:39:18Z
updated: 2026-12-20T02:39:18Z
---

# vinnor: The Bondy–Erdős bound for three-colour Ramsey numbers of cycles

[[ramsey_theory/_index|..]]

[[ramsey_theory/vinnor_2026_bondy_erdos_bound_three_colour_ramsey_numbers_cycles/theorem_1|theorem_1]]: The account vinnor claims that every three-coloring of the edges of
$K_{4n-3}$ has a monochromatic simple $n$-cycle for every $n\ge4$.

***

The account `vinnor`, *The Bondy–Erdős bound for three-colour Ramsey
numbers of cycles*,
[written proposal and Lean development](https://github.com/vinnor/proof-ledger/tree/76eb2acc6d9888f388fe8d6e65523c21ba123f00/erdos/erdos-556),
14 December 2026. The associated
[Hexagon record](https://hexagonmath.org/2612.02398v1), 15 December 2026,
titles the work *A Machine-Verified Proof of the Bondy–Erdős Bound
$R_3(C_n)\le4n-3$ for All $n\ge4$ (Erdős Problem #556)*. The repository's
`LICENSE` gives MIT and Hexagon gives CC BY 4.0, read 20 December 2026.
No file of this source is held.

[[ramsey_theory/vinnor_2026_bondy_erdos_bound_three_colour_ramsey_numbers_cycles/theorem_1|Theorem 1]]
is the modified Statement of
[[../wiki/problems/ramsey_theory/E0556/_index|Problem 556]].
The written proposal treats even lengths by cycle extension and weighted
paths. For odd lengths it analyzes induced bipartite subgraphs and the
placement of vertices outside them. The repository distinguishes its
formal argument from the manuscript's calculations.

**Read status.** Claims checked. The printed theorem, formal definitions,
final assembly, audit notes and Hexagon record were read on 20 December
2026. No independent proof review, build or replay was made here.
