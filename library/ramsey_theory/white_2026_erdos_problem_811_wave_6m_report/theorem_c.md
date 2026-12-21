---
name: ramsey_theory/white_2026_erdos_problem_811_wave_6m_report/theorem_c
title: "Theorem C. Forests and graphs with triangle core"
desc: |
  The report claims that color degree at least $v-1$ forces a rainbow
  copy of each such graph on $v$ vertices with as many edges as colors.
created: 2026-12-20T02:39:18Z
updated: 2026-12-20T02:39:18Z
---

***

**Statement.**
[[ramsey_theory/white_2026_erdos_problem_811_wave_6m_report/_index|The report]],
Section 4, Theorem C, (7), considers a finite simple graph $G$ with $v$
vertices and $m\ge1$ edges. If $G$ is a forest or its 2-core is a single
triangle, every balanced $m$-coloring of $K_{mt+1}$ is claimed to contain
a rainbow $G$ for $t\ge v-1$.

**Proof pointer.** Start with the triangle from
[[ramsey_theory/white_2026_erdos_problem_811_wave_6m_report/theorem_a|Theorem A]]
if the core is nonempty. Assign the remaining colors bijectively to the
forest edges.
When a new vertex is needed, at most $v-2$ neighbors of its parent are
already used.

**Read status.** Claims checked on 2026-12-20 against Theorem C and its
two proof cases. The same statement appears in the 5 October archive.
The proof has not been independently verified.

## Bears on

- [[../wiki/problems/ramsey_theory/E0811/_index|Problem 811]]. The second case
  extends the triangle to arbitrary attached trees and separate forests.
