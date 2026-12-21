---
name: set_systems/mineev_devin_2026_resolving_erdos_problem_725/theorem_1_1
title: Theorem 1.1 on Latin rectangles
desc: |
  Mineev and Devin state a factorial and exponential approximation with
  relative error tending uniformly to zero for $0\le k<n$.
created: 2026-12-20T02:33:19Z
updated: 2026-12-20T02:33:19Z
---

***

[[set_systems/mineev_devin_2026_resolving_erdos_problem_725/_index|Mineev and Devin]],
Theorem 1.1 (p. 2). Let $L(k,n)$ count $k\times n$ arrays over $n$ symbols
with no repetition in any row or column. Put

$$
\Phi(k,n)=(n!)^k\left(\frac{n!}{(n-k)!}\right)^{2n}
\frac{((n-k)n)!}{(n^2)!}\exp\left(-\frac{k}{2}+\frac{k}{3n}\right).
$$

**Statement.** The paper claims that
$\sup_{0\le k<n}|L(k,n)/\Phi(k,n)-1|\to0$ as $n\to\infty$. The Lean
theorem `Erdos725Target.erdos_725` in `Solution.lean` states that for
every function $k:\mathbb N\to\mathbb N$ with $k(n)\le n$ for all $n$,

$$
L(k(n),n)\sim\Phi(\min(k(n),n-1),n).
$$

This uses `answer` in `Erdos725Target.lean`, including the
[[set_systems/mineev_devin_2026_resolving_erdos_problem_725/corollary_1_2|square case]].

**Proof pointer.** The outline on p. 2 uses switchings and spectral
estimates to count rectangles missing at least $n^{0.55}$ rows. Near a
square it splits a square into two rectangles on complementary regular
bipartite graphs. The number of ordered decompositions of the denser
graph into matchings is claimed to vary by a factor $1+o(1)$, so the
count of possible missing graphs relates the two ranges. See Sections 6–11.

**Read status.** Claims checked on p. 2 and in the Lean definitions and
theorem. Only the outline and selected proof steps were read.

## Bears on

- [[../wiki/problems/set_systems/E0725/_index|Problem 725]].
  This includes heights arbitrarily
  close to the number of columns.
