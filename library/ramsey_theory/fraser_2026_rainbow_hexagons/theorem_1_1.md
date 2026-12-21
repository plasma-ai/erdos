---
name: ramsey_theory/fraser_2026_rainbow_hexagons/theorem_1_1
title: "Theorem 1.1. Rainbow hexagons"
desc: |
  Fraser claims a rainbow six-cycle in every balanced six-coloring of
  $K_{6d+1}$ for all sufficiently large $d$.
created: 2026-12-20T02:39:18Z
updated: 2026-12-20T02:39:18Z
---

***

**Statement.** [[ramsey_theory/fraser_2026_rainbow_hexagons/_index|Fraser]],
Theorem 1.1 (p. 1), claims that there exists $d_0$ such that for every
$d\ge d_0$, any six-coloring of $K_{6d+1}$ in which every vertex sees
exactly $d$ edges of each color has a simple six-cycle with six distinct
edge colors. No value of $d_0$ is given.

**Proof pointer.** Sections 1.3 and 11 reduce to stability and a counting
argument near a partition with three colors within parts and three across.
For stability Fraser uses graph limits and excludes possible supports of
joint distributions by linear programming and propositional certificates.
Section 12.3 describes the Lean proof. The theorem
`Erdos811.erdos811_C6_proved` in `lean/Erdos811/Remaining/Final.lean`
uses the two certificate families. The author reports 1835 calls to
`native_decide`, which rely on the compiler.

**Read status.** Claims checked on 2026-12-20 against pp. 1--5,
`Statement.lean` and the final declaration. Selected proof steps were
read. The certificates were not checked and the proof was not replayed.

## Bears on

- [[../wiki/problems/ramsey_theory/E0811/_index|Problem 811]]. This is the large
  order question for the hexagon singled out by Erdős.
