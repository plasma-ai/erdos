---
name: ramsey_theory/russell_2026_regularity_free_resolution_bondy_erdos_three_color_cycle_ramsey_conjecture/theorem_1_1
title: Theorem 1.1 on the Bondy–Erdős bound
desc: |
  Russell claims $R_3(C_n)\le4n-3$ for all $n\ge4$, with equality at
  every odd $n\ge5$.
created: 2026-12-20T02:39:18Z
updated: 2026-12-20T02:39:18Z
---

***

**Source.**
[[ramsey_theory/russell_2026_regularity_free_resolution_bondy_erdos_three_color_cycle_ramsey_conjecture/_index|Russell]],
version 1.0.0, `paper/ERDOS556_COMPLETE_PAPER.pdf`, Theorem 1.1, p. 2,
and `lean/src/Erdos556Main.lean`.

**Statement.** For every integer $k\ge2$ Russell claims

$$
\operatorname{ex}(8k-3,C_{2k})<\tfrac13\binom{8k-3}{2},
\qquad R_3(C_{2k+1})=8k+1.
$$

A largest color class on $8k-3$ vertices has at least one third of all
edges, so the first inequality would give $R_3(C_{2k})\le8k-3$.
Together these imply $R_3(C_n)\le4n-3$ for every $n\ge4$.

**Proof pointer.** The paper uses weighted path estimates and cycle
shortening for even lengths. The Lean theorem `Erdos556Main.erdos_556_odd_eq`
splits off the small cases and treats $k\ge14$ in one argument.
`Erdos556Main.erdos_556_upper_coloring` combines this with the even case
to force a cycle subgraph in a color class of every edge partition.
`Erdos556.erdos_556` gives the Ramsey inequality.

**Read status.** Claims checked. The Ramsey conclusions were compared
with the direct coloring and infimum statements. The stronger extremal
inequality is recorded from the paper. No formal replay was performed.
