---
name: ramsey_theory/white_2026_erdos_problem_811_wave_6m_report/theorem_a
title: "Theorem A. Counting rainbow triangles"
desc: |
  The report states an identity giving a positive number of rainbow
  triangles for three or more colors.
created: 2026-12-20T02:39:18Z
updated: 2026-12-20T02:39:18Z
---

***

**Statement.** In a balanced $m$-coloring of $K_{mt+1}$, let $R$ count
rainbow triangles and $M$ monochromatic triangles.
[[ramsey_theory/white_2026_erdos_problem_811_wave_6m_report/_index|The report]],
Section 2, Theorem A, (1), states

$$
R=\frac{(mt+1)m}{3}\left(t+\frac{m-3}{2}t^2\right)+2M.
$$

In particular $R>0$ for $m\ge3$ and $t\ge1$.

**Proof pointer.** Count pairs of incident edges of like color, first
at each vertex and then by the number of colors on the triangle they span.

**Read status.** Claims checked on 2026-12-20 against (1)--(2), with the
counting argument read for structure.

## Bears on

- [[../wiki/problems/ramsey_theory/E0811/_index|Problem 811]]. Supplies the core
  triangle in the report's Theorem C.
