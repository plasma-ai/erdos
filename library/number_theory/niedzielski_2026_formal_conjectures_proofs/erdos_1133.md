---
name: number_theory/niedzielski_2026_formal_conjectures_proofs/erdos_1133
title: Erdos1133.erdos_1133
desc: |
  Niedzielski's Lean theorem states the robust interpolation obstruction
  for real polynomials and allows repeated nodes.
created: 2026-12-20T02:30:32Z
updated: 2026-12-20T02:30:32Z
---

***

**Source.** Skyler Niedzielski,
[[number_theory/niedzielski_2026_formal_conjectures_proofs/_index|Formal Conjectures Proofs]],
[FormalConjecturesProofs/Erdos1133RobustInterpolationFC.lean](https://github.com/ChironTheCentaur/formal-conjectures-proofs/blob/ad457f7f3d77c13376a0b28090c851d00f10d9bd/FormalConjecturesProofs/Erdos1133RobustInterpolationFC.lean),
lines 3495–3715. The file was pushed on 6 December 2026 and is unchanged
in the version
[Palomar registered](https://palomar-registry.org/entry?id=PALOMAR-2026-12-13-000011&version=1)
on 13 December. The file header gives Apache-2.0 (read 20 December 2026).
The accompanying `formalization.yaml` credits Gemini with assistance and
identifies Yang's Theorem 2.1 as the source of the result.

**Statement.** For every real $C>0$ there is an $\epsilon>0$ such that
for all sufficiently large $n$ and all $x_1,\ldots,x_n\in[-1,1]$, some
$y_1,\ldots,y_n\in[-1,1]$ force the following conclusion. Every real
polynomial of degree strictly below $(1+\epsilon)n$ matching $y_i$ at
$x_i$ for at least $(1-\epsilon)n$ indices has absolute value greater
than $C$ somewhere on $[-1,1]$. The points may coincide. There is no
additional hypothesis on the theorem.

**Proof pointer.** The proof assumes bounded interpolants for all label
vectors and specializes to signs. In the Chebyshev basis the resulting
vectors of values have squared error at most $(C+1)^2\epsilon n$ from
the signs. The argument applies a spectral decomposition of the evaluation
matrix and concludes with `erdos_1133_kernel_contradiction`.

**Read status.** Claims checked. The statement, selected proof steps
and the challenge in `Palomar/RobustInterpolationAndLocallyRamseyGraphs/`
were read. The
[registry record](https://data.palomar-registry.org/entries/PALOMAR-2026-12-13-000011-v1.json)
reports verification with con-ron and nanoda on 11 December 2026 for
the bundle of 25 theorems. No proof was built or replayed here.

**Bears on.**

- [[../wiki/problems/polynomials/E1133/_index|Problem 1133]] is the
  exact matching case. This statement covers it without asserting Yang's
  quantitative estimates for approximate matching.
