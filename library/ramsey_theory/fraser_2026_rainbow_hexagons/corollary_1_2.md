---
name: ramsey_theory/fraser_2026_rainbow_hexagons/corollary_1_2
title: "Corollary 1.2. The minimum color degree for a rainbow hexagon"
desc: |
  For sufficiently large even $d$ Fraser claims that the exact forcing
  threshold in six colors on $6d+1$ vertices is $d$.
created: 2026-12-20T02:39:18Z
updated: 2026-12-20T02:39:18Z
---

***

**Statement.** [[ramsey_theory/fraser_2026_rainbow_hexagons/_index|Fraser]],
Corollary 1.2 (p. 2), takes even $d\ge d_0$ as in
[[ramsey_theory/fraser_2026_rainbow_hexagons/theorem_1_1|Theorem 1.1]]
and $n=6d+1$. A minimum degree of at least $d$ in every color of a
six-coloring of $K_n$ is claimed to force a rainbow $C_6$. At minimum
degree at least $d-1$ in every color there is a coloring without one.
Thus the claimed threshold is $d=\lfloor n/6\rfloor$.

**Proof pointer.** Section 11 (pp. 41--42) uses the degree sum to force
exact balance at $d$. For the lower example split the vertices into
parts of sizes $3d$ and $3d+1$, with three colors within and three
across. A rainbow hexagon would cross the cut exactly three times.

**Read status.** Claims checked on 2026-12-20 against p. 2 and the proof
steps on pp. 41--42. The argument has not been independently verified.

## Bears on

- [[../wiki/problems/ramsey_theory/E0811/_index|Problem 811]]. Gives the
  quantitative version for all sufficiently large $n\equiv1\pmod{12}$.
