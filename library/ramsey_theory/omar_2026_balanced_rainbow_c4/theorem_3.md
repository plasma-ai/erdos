---
name: ramsey_theory/omar_2026_balanced_rainbow_c4/theorem_3
title: "Theorem 3. Graphs whose 2-core is a four-cycle"
desc: |
  Omar gives a sufficient color degree for forcing a rainbow copy of a
  four-cycle with attached trees and separate forest components.
created: 2026-12-20T02:39:18Z
updated: 2026-12-20T02:39:18Z
---

***

**Statement.** [[ramsey_theory/omar_2026_balanced_rainbow_c4/_index|Omar]],
Theorem 3 (p. 10), takes a finite simple graph $G$ on $v$ vertices
with $m\ge4$ edges and 2-core $C_4$, allowing isolated vertices. For
$n=md+1$ with $nd$ even, every balanced $m$-coloring of $K_n$ is claimed
to contain a rainbow $G$ if $d\ge\max(v-1,4)$ for $m=4$, or $d\ge v-1$
for $m\ge5$.

**Proof pointer.** The thresholds exclude the exception in
[[ramsey_theory/omar_2026_balanced_rainbow_c4/theorem_2|Theorem 2]].
After embedding the four-cycle, assign the unused colors to the forest
edges and add one new vertex at a time.

**Read status.** Claims checked against (8) and the embedding argument
on 2026-12-20. The proof has not been independently verified.

## Bears on

- [[../wiki/problems/ramsey_theory/E0811/_index|Problem 811]]. Covers the family
  with 2-core $C_4$ at every edge count $m\ge4$.
