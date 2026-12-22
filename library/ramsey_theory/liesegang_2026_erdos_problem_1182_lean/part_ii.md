---
name: ramsey_theory/liesegang_2026_erdos_problem_1182_lean/part_ii
title: Erdos1182.erdos_1182.parts.ii
desc: |
  Liesegang proves $F(n)=\Theta(n)$.
created: 2026-12-20T02:39:18Z
updated: 2026-12-22T02:47:05Z
---

***

**Source.**
[[ramsey_theory/liesegang_2026_erdos_problem_1182_lean/_index|Liesegang]],
`Solution.lean`, `erdos_1182.parts.ii`. Definitions are in
`Erdos1182/Defs.lean`.

**Statement.** Let $F(n)$ be the largest $q\le\binom n2$ for which
every connected simple graph on $n$ vertices with at most $q$ edges has
Ramsey number $2n-1$ against the triangle. The order is linear,
with positive lower and upper constants for all sufficiently large $n$.

**Proof pointer.** In `Erdos1182/PartII.lean`, `F_ge_pred` gives
$F(n)\ge n-1$ for $n\ge2$ and `F_le` gives $F(n)\le513n$ for $n\ge82$.
The first bound uses a tree embedding. For the second, adding a star
connects a sparse graph with edges between every two sufficiently large
disjoint sets. A red blow-up of $C_5$ prevents a blue copy of this graph.

**Read status.** Proof verified by
[[ramsey_theory/liesegang_2026_erdos_problem_1182_lean/evidence/verify/replay_receipt|kernel replay]]
on 22 December 2026. The
[[ramsey_theory/liesegang_2026_erdos_problem_1182_lean/evidence/verify/statement_fidelity/grade|graded statement review]]
confirms the linear order and checks that the cap is redundant for
$n\ge3$. The numerical upper bound is a step in the proof and had
no separate statement review.

**Bears on.** Part (ii) concerns the universal threshold of
[[../wiki/problems/ramsey_theory/E1182/_index|Problem 1182]].
