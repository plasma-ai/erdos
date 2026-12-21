---
name: additive_combinatorics/discovery_lab_2026_asymptotic_solution_erdos_problem_819/proposition_2_2
title: Proposition 2.2 on a colored cyclic set
desc: |
  Discovery Lab claims that almost all residues modulo a suitable $L$ are
  sums of differently colored members of a set of size near $\sqrt{2L}$.
created: 2026-12-20T02:33:19Z
updated: 2026-12-20T02:33:19Z
---

***

**Statement.** For every $0<\delta\le1/2$ there are positive integers
$L,M$, sets $X,Y\subseteq\mathbb Z/L\mathbb Z$ and a coloring $\chi$ of
that group with $M$ available colors such that

$$
1\le\delta\sqrt{2L},\qquad |X|\le(1+\delta)^3\sqrt{2L},\qquad
|Y|\ge(1-\delta)^2L.
$$

For every $y\in Y$ there exist $x,x'\in X$ with $x+x'=y$ and
$\chi(x)\ne\chi(x')$. This is Proposition 2.2, p. 3, (2.3), of
[[additive_combinatorics/discovery_lab_2026_asymptotic_solution_erdos_problem_819/_index|Discovery Lab's manuscript]].

**Proof pointer.** Sections 3 and 4. Several copies of each phase allow
pairs for a target residue to form a matching. A common choice of small
fibers is used across the matchings. The phases label the colors for
the enlargement in
[[additive_combinatorics/discovery_lab_2026_asymptotic_solution_erdos_problem_819/theorem_1_1|Theorem 1.1]].

**Read status.** Claims checked against p. 3 and the Lean declarations
`Seed` in `Base.lean` and `seed` in `Seed819.lean` on 20 December 2026.
The proof outline on p. 2 was read. The proof was not verified.

**Bears on.** Discovery Lab and Howe's team use this input to claim the
sharp asymptotic in
[[../wiki/problems/additive_combinatorics/E0819/_index|Problem 819]].
